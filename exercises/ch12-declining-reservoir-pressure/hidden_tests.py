import numpy as np

# ── (a) FRESH well + FRESH pressure schedule the visible tests never used ─
# A hardcoded `rates` array (tuned for PB=2800, J=5, ...) cannot pass this.
Pb2, J2, Pwh2, depth2, tid2 = 2500.0, 6.0, 200.0, 8500.0, 2.992
Pe2 = np.array([4800.0, 4000.0, 3200.0])
r2 = depletion_profile(Pe2, Pb2, J2, Pwh2, depth2, tid2)
expect_true(len(r2) == len(Pe2),
            name="fresh schedule: one stable rate per Pe")
expect_true(np.all(r2 > 0.0),
            name="fresh schedule: well still flowing at every pressure")


# ── (b) depletion_profile must equal element-wise stable_operating_rate ──
# (depletion_profile is just the per-Pe map -- it cannot return a constant array)
_direct = np.array([stable_operating_rate(pe, Pb2, J2, Pwh2, depth2, tid2)
                    for pe in Pe2])
expect_true(np.allclose(r2, _direct, atol=5.0),
            name="depletion_profile == stable_operating_rate applied per Pe",
            hint="depletion_profile maps stable_operating_rate over Pe_values.")


# ── (b) Independent recompute of ONE stable point WITHOUT brentq/student fn ─
# Re-derive the inverse IPR inline, build a fine q-grid, take the RIGHTMOST
# sign change of ipr_pwf(q) - TPR(q), and bisect it by hand.
def _ipr_pwf(q, Pe, Pb, J):
    qb = J * (Pe - Pb)
    qo_max = qb + J * Pb / 1.8
    if q <= qb:
        return Pe - q / J
    frac = (q - qb) / (qo_max - qb)
    disc = 0.2 ** 2 - 4 * 0.8 * (frac - 1)
    if disc < 0:
        return 0.0
    x = (-0.2 + np.sqrt(disc)) / (2 * 0.8)
    return max(x * Pb, 0.0)

def _indep_stable_root(Pe, Pb, J, Pwh, depth, tubing_id):
    qb = J * (Pe - Pb)
    qo_max = qb + J * Pb / 1.8
    def resid(q):
        return _ipr_pwf(q, Pe, Pb, J) - tubing_performance(Pwh, depth, tubing_id, max(q, 1))
    qgrid = np.linspace(50.0, qo_max * 0.99, 700)
    rg = np.array([resid(q) for q in qgrid])
    root = None
    for i in range(len(qgrid) - 1):              # walk left->right; keep the last bracket
        if rg[i] * rg[i + 1] < 0:
            lo, hi = qgrid[i], qgrid[i + 1]
            for _ in range(100):                 # manual bisection -- no brentq
                mid = 0.5 * (lo + hi)
                if resid(lo) * resid(mid) <= 0:
                    hi = mid
                else:
                    lo = mid
            root = 0.5 * (lo + hi)
    return 0.0 if root is None else root

_root = _indep_stable_root(4000.0, Pb2, J2, Pwh2, depth2, tid2)
expect(stable_operating_rate(4000.0, Pb2, J2, Pwh2, depth2, tid2), _root,
       tol={"abs": 5.0},
       name="stable rate matches an independent grid+bisection solve",
       hint="The highest IPR=TPR crossing, recomputed from scratch.")


# ── (c)(i) The returned rate is a genuine IPR=TPR crossing ──────────────
q_star = stable_operating_rate(4000.0, PB, J, PWH, DEPTH, TUBING_ID)
expect_true(q_star > 0.0, name="stable rate at Pe=4000 (main constants) is positive")
_ipr_p = _ipr_pwf(q_star, 4000.0, PB, J)
_tpr_p = tubing_performance(PWH, DEPTH, TUBING_ID, max(q_star, 1))
expect(_ipr_p, _tpr_p, tol={"abs": 5.0},
       name="at the operating rate, IPR pressure equals TPR pressure (true crossing)",
       hint="A genuine root: ipr_pwf(q*) == tubing_performance(...,q*).")


# ── (c)(ii) Strict monotonic depletion decline on the fresh schedule ────
expect_true(np.all(np.diff(r2) < 0),
            name="fresh schedule: stable rate falls strictly as Pe drops")


# ── (c)(iii) The well eventually DIES -> artificial-lift trigger ─────────
# At a low Pe the IPR no longer reaches the stable limb of the TPR: no
# crossing exists, so stable_operating_rate must return EXACTLY 0.0.
expect(stable_operating_rate(2200.0, PB, J, PWH, DEPTH, TUBING_ID), 0.0,
       tol={"abs": 1e-9},
       name="well dies at low Pe (Pe=2200): no stable crossing -> 0.0",
       hint="Return 0.0 when residual(q) has no sign change on the q-grid.")


# ── (c)(iv) Higher reservoir pressure always gives a higher stable rate ──
_hi = stable_operating_rate(5000.0, PB, J, PWH, DEPTH, TUBING_ID)
_mid = stable_operating_rate(4000.0, PB, J, PWH, DEPTH, TUBING_ID)
_lo = stable_operating_rate(3000.0, PB, J, PWH, DEPTH, TUBING_ID)
expect_true(_hi > _mid > _lo > 0.0,
            name="more reservoir pressure -> deeper drawdown capacity -> higher rate")

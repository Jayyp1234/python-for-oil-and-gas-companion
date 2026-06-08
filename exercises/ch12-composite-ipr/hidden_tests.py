import numpy as np


# ── Fresh well: parameters the visible tests never used ──────────────────
# A hardcoded transition_rate (returning 14000) cannot pass this.
Pe2, Pb2, J2 = 4400.0, 3000.0, 8.0
qb2 = J2 * (Pe2 - Pb2)   # independent recompute = 8*(4400-3000) = 11200
expect(transition_rate(Pe2, Pb2, J2), qb2, tol={"abs": 1e-6},
       name="fresh well: transition_rate matches qb = J*(Pe - Pb)",
       hint="The rate at the bubble point is J*(Pe - Pb), nothing else.")

# ── Independent from-scratch composite recompute (does NOT call composite_ipr) ─
# Rebuild the linear-above-Pb / Vogel-below-Pb curve by hand and compare the
# whole array. A fabricated curve cannot match this for a fresh well.
def _comp(pw):
    if pw >= Pb2:
        return J2 * (Pe2 - pw)
    qo_max2 = qb2 + J2 * Pb2 / 1.8
    return qb2 + (qo_max2 - qb2) * (1 - 0.2 * (pw / Pb2) - 0.8 * (pw / Pb2) ** 2)

PWF2 = np.linspace(0, Pe2, 30)
expect_true(np.allclose(composite_ipr(Pe2, Pb2, J2, PWF2),
                        [_comp(p) for p in PWF2], atol=1e-6),
            name="fresh well: composite_ipr matches an independent recompute",
            hint="Linear above Pb, Vogel below; they meet at qb.")

# ── Physical-relationship anchors on the base OML-127 well ───────────────
# 1) Continuity at the bubble point: no jump across Pb. The linear branch and
#    the Vogel branch evaluate to the same rate just above and just below Pb.
expect(composite_ipr(PE, PB, J, [PB + 0.01])[0],
       composite_ipr(PE, PB, J, [PB - 0.01])[0], tol={"abs": 1.0},
       name="composite IPR is continuous at the bubble point (no jump)",
       hint="qb = J*(Pe - Pb) is exactly where the two branches meet.")

# 2) The rate at Pwf = Pb equals the transition (bubble-point) rate.
expect(composite_ipr(PE, PB, J, [PB])[0], q_transition, tol={"abs": 1.0},
       name="rate at Pwf=Pb equals the transition rate",
       hint="At Pwf=Pb the linear branch gives J*(Pe - Pb) = qb.")

# 3) Vogel gas-interference penalty: below Pb the composite rate must be LESS
#    than the naive linear extrapolation J*(Pe - Pwf). Two-phase flow near the
#    wellbore chokes deliverability, so the true rate falls short.
expect_true(composite_ipr(PE, PB, J, [1000.0])[0] < J * (PE - 1000.0),
            name="below Pb the composite rate is below the linear extrapolation",
            hint="Gas liberation impedes oil flow -> Vogel penalty.")

# 4) Monotonic decrease: as Pwf rises from 0 to Pe, deliverability falls.
_curve = composite_ipr(PE, PB, J, np.linspace(0, PE, 300))
expect_true(np.all(np.diff(_curve) <= 1e-9),
            name="rate decreases monotonically as Pwf increases",
            hint="Lower drawdown -> lower rate, all the way up the curve.")

# 5) qo_max consistency: the reported AOF equals the rate at Pwf=0.
expect(qo_max, float(composite_ipr(PE, PB, J, [0.0])[0]), tol={"abs": 1e-6},
       name="reported qo_max equals composite_ipr at Pwf=0")

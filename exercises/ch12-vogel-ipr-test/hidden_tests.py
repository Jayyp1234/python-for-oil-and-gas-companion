import numpy as np


# ── Fresh inputs: a DIFFERENT test point/reservoir the visible tests never used ─
# A `return 1921.57` hardcode cannot pass this. We recompute qo_max from scratch.
_Pe2 = 3500.0
_q2 = 900.0
_pwf2 = 1800.0
_r2 = _pwf2 / _Pe2
_qmax2 = _q2 / (1 - 0.2 * _r2 - 0.8 * _r2**2)   # independent closed-form recompute
expect(qo_max_from_test(_Pe2, _q2, _pwf2), _qmax2, tol={"rel": 1e-9},
       name="fresh test point: qo_max_from_test matches independent closed form",
       hint="qo_max = q_test / (1 - 0.2*r - 0.8*r**2).")

# ── Round-trip: the recovered qo_max must reproduce the ORIGINAL test rate ─────
# Plugging the fitted qo_max back into Vogel at PWF_TEST must return Q_TEST.
# This defeats any hardcoded answer that ignores the actual test data.
expect(float(vogel_ipr(PE, qo_max, [PWF_TEST])[0]), Q_TEST, tol={"abs": 1e-3},
       name="fitted qo_max reproduces the well-test rate (round-trip)",
       hint="If qo_max is right, vogel_ipr(PE, qo_max, [PWF_TEST]) == Q_TEST.")

# ── Independent recompute of the whole curve (no call to vogel_ipr) ───────────
_r = np.linspace(0, PE, 200) / PE
_q_ref = qo_max * (1 - 0.2 * _r - 0.8 * _r**2)
expect_true(np.allclose(q_curve, _q_ref, atol=1e-6),
            name="q_curve matches an independent Vogel recompute")

# ── Physical relationship: Vogel curve is monotonically decreasing in Pwf ─────
_pwf_grid = np.linspace(0, PE, 50)
_q_grid = vogel_ipr(PE, qo_max, _pwf_grid)
expect_true(np.all(np.diff(_q_grid) <= 1e-9),
            name="rate is monotonically non-increasing as Pwf rises",
            hint="Higher flowing pressure -> less drawdown -> less rate.")

# ── Limiting behavior: at Pwf = Pe the rate is exactly zero ───────────────────
expect(float(vogel_ipr(PE, qo_max, [PE])[0]), 0.0, tol={"abs": 1e-6},
       name="rate is zero when Pwf == Pe (no drawdown, no flow)")

# ── Limiting behavior: at Pwf = 0 the rate is exactly qo_max ──────────────────
expect(float(vogel_ipr(PE, qo_max, [0.0])[0]), qo_max, tol={"abs": 1e-6},
       name="rate equals qo_max when Pwf == 0 (absolute open flow)")

# ── Two-phase concavity: Vogel bulges ABOVE the endpoint chord ───────────────
# The straight line joining (Pwf=0 -> qo_max) and (Pwf=Pe -> 0) gives
# 0.5*qo_max at Pwf=Pe/2. Vogel's curve is concave (d^2q/dPwf^2 = -1.6*qo_max/Pe^2
# < 0), so the real Vogel rate at Pwf=Pe/2 lies ABOVE that chord.
expect_true(q_at_half > 0.5 * qo_max,
            name="Vogel rate at Pwf=Pe/2 exceeds the linear-chord midpoint (concavity)",
            hint="ratio=0.5 -> 0.7*qo_max, which is greater than 0.5*qo_max.")

# ── The fresh qo_max also round-trips on its own test point ──────────────────
expect(float(vogel_ipr(_Pe2, qo_max_from_test(_Pe2, _q2, _pwf2), [_pwf2])[0]),
       _q2, tol={"abs": 1e-6},
       name="fresh fit also reproduces its own well-test rate")

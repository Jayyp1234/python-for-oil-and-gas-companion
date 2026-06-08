import numpy as np


# ── Fresh inputs the visible tests never used ───────────────────────────
# A `return 21600.0`-style hardcode cannot survive a fresh Pwf array.
PWF_FRESH = np.array([3000.0, 2500.0, 500.0])
_q_fresh = np.asarray(linear_ipr(PE, J, PWF_FRESH), dtype=float)
expect_true(len(_q_fresh) == len(PWF_FRESH),
            name="fresh array: one rate per Pwf")

# Independent from-scratch recompute (does NOT call linear_ipr): plain arithmetic.
_expected_fresh = J * (PE - PWF_FRESH)
for _i in range(len(PWF_FRESH)):
    expect(float(_q_fresh[_i]), float(_expected_fresh[_i]), tol={"rel": 1e-9},
           name=f"fresh Pwf={PWF_FRESH[_i]:.0f}: qo matches J*(Pe-Pwf)",
           hint="qo = J * (Pe - Pwf), element by element.")

# A single-element ("scalar-style") array must also work.
_q_single = np.asarray(linear_ipr(PE, J, [1500.0]), dtype=float)
expect(float(_q_single[0]), float(J * (PE - 1500.0)), tol={"rel": 1e-9},
       name="single-element input returns J*(Pe-Pwf)")

# ── AOF recomputed independently as J*Pe (no call to linear_ipr) ────────
expect(aof, float(J * PE), tol={"abs": 1e-6},
       name="absolute open flow equals J*Pe (independent recompute)")

# ── Defining property of a straight line: constant slope == J ───────────
# For two distinct Pwf inside (0, Pe), the secant slope of rate vs Pwf must
# equal J exactly.  A hardcoded constant return gives slope 0, not J.
_p1, _p2 = 500.0, 1500.0   # _p1 < _p2, both inside (0, Pe)
_q1 = float(np.asarray(linear_ipr(PE, J, [_p1]), dtype=float)[0])
_q2 = float(np.asarray(linear_ipr(PE, J, [_p2]), dtype=float)[0])
_slope = (_q1 - _q2) / (_p2 - _p1)   # rate drops as Pwf rises -> equals +J
expect(_slope, J, tol={"rel": 1e-9},
       name="IPR slope is constant and equals the productivity index J",
       hint="d(qo)/d(drawdown) = J: every psi of drawdown buys J STB/day.")

# ── Monotonic decrease: rate is non-increasing as Pwf increases ─────────
_pwf_sweep = np.linspace(0.0, PE, 40)
_q_sweep = np.asarray(linear_ipr(PE, J, _pwf_sweep), dtype=float)
expect_true(bool(np.all(np.diff(_q_sweep) <= 1e-9)),
            name="rate is monotonically non-increasing as Pwf rises",
            hint="Higher Pwf means less drawdown, hence less flow.")

# ── Boundary: no flow when Pwf = Pe (zero drawdown) ─────────────────────
_q_boundary = float(np.asarray(linear_ipr(PE, J, [PE]), dtype=float)[0])
expect(_q_boundary, 0.0, tol={"abs": 1e-6},
       name="no flow when Pwf = Pe (zero drawdown -> zero rate)",
       hint="qo = J * (Pe - Pe) = 0.")

# ── Full independent recompute of the visible q_test array ──────────────
_expected_test = J * (PE - np.array([2000.0, 1000.0, 0.0]))
expect_true(np.allclose(np.asarray(q_test, dtype=float), _expected_test, rtol=1e-9, atol=1e-6),
            name="q_test matches an independent J*(Pe-Pwf) recompute")

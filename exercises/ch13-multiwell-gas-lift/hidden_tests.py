import numpy as np
from scipy.optimize import brentq


# ── Independent optimum via marginal-equalization (water-filling) ────────
# This does NOT call optimize_gas_lift. At an interior optimum every well's
# marginal gain d(oil)/d(gas) = a_i*b_i/(b_i+g_i)^2 equals a common shadow
# price lambda, so g_i = clip(sqrt(a_i*b_i/lambda) - b_i, 0, cap). Solve for
# the lambda that exhausts the budget, then evaluate the oil from scratch.
def _waterfill(q_base, a, b, total_gas, cap):
    q_base = np.asarray(q_base, float)
    a = np.asarray(a, float)
    b = np.asarray(b, float)

    def alloc(lmbda):
        g = np.sqrt(a * b / lmbda) - b
        return np.clip(g, 0.0, cap)

    def budget_gap(lmbda):
        return alloc(lmbda).sum() - total_gas

    # lambda large -> little gas; lambda small -> lots of gas. Bracket the root.
    lo, hi = 1e-9, 1.0e6
    lmbda = brentq(budget_gap, lo, hi, xtol=1e-12, rtol=1e-14)
    g = alloc(lmbda)
    oil = float(np.sum(q_base + a * g / (b + g)))
    return g, oil


# ── (a) Independent recompute matches the student optimum at the budget ──
_g_ref, _oil_ref = _waterfill(Q_BASE, A_GAIN, B_HALF, TOTAL_GAS, WELL_GAS_CAP)
expect(total_opt_oil, _oil_ref, tol={"abs": 0.5},
       name="optimized oil matches an independent water-filling solve",
       hint="At the interior optimum all marginals equalize -- a closed-form check.")
expect(float(_g_ref.sum()), 3500.0, tol={"abs": 1.0},
       name="independent water-filling also spends the full 3500 Mscf/d budget")

# ── (b) FRESH budget the visible tests never used: total_gas = 2000 ──────
# A hardcoded 4895 cannot pass this -- less gas must give strictly less oil.
_g2, _oil2, _eq2, _pct2 = optimize_gas_lift(Q_BASE, A_GAIN, B_HALF, 2000.0, WELL_GAS_CAP)
_g2_ref, _oil2_ref = _waterfill(Q_BASE, A_GAIN, B_HALF, 2000.0, WELL_GAS_CAP)
expect(_oil2, _oil2_ref, tol={"abs": 0.5},
       name="fresh budget 2000: student optimum matches independent water-filling")
expect_true(_oil2 < total_opt_oil,
            name="more gas -> more oil: opt(2000) < opt(3500)",
            hint="The response curve is increasing, so a bigger budget never hurts.")
expect_true(_oil2 >= _eq2,
            name="fresh budget 2000: optimum still beats (or ties) the equal split")
expect(float(_g2.sum()), 2000.0, tol={"abs": 1.0},
       name="fresh budget 2000: the whole 2000 Mscf/d is allocated")

# ── (c) Marginal-analysis relationship at the 3500 optimum ──────────────
# Every interior (0 < g < cap) well must share the SAME marginal gain.
_g, _oil, _eq, _pct = optimize_gas_lift(Q_BASE, A_GAIN, B_HALF, TOTAL_GAS, WELL_GAS_CAP)
_g = np.asarray(_g, float)
_marg = A_GAIN * B_HALF / (B_HALF + _g) ** 2
_interior = (_g > 1e-6) & (_g < WELL_GAS_CAP - 1e-6)
expect_true(_interior.sum() >= 2,
            name="at least two wells sit in the interior (neither shut nor capped)")
expect(float(_marg[_interior].max() - _marg[_interior].min()), 0.0, tol={"abs": 5e-3},
       name="all interior wells share one marginal gain (equal-marginal principle)",
       hint="d(oil)/d(gas) = a*b/(b+g)^2 -- equal across uncapped wells at the optimum.")

# ── (c) Consistency of the reported percentage improvement ──────────────
expect(_pct, (_oil - _eq) / _eq * 100.0, tol={"rel": 1e-6},
       name="reported pct_improvement equals (opt - equal)/equal * 100")
expect_true(_oil >= _eq,
            name="optimized oil is never below the equal-split oil")

import numpy as np
import matplotlib.pyplot as plt

# ── Defeat hardcoding: call on a FRESH well with different qi/Di/length ───
# OD-021: lighter decline, longer history. The same q = qi - Di·Np identity
# must hold, so slope -> -Di and x-intercept -> qi/Di for THESE numbers.
_DPM = 30.44
_qi2, _di2 = 2200.0, 0.07
_t2 = np.arange(48)
_q2 = 2200.0 * np.exp(-0.07 * _t2)

_slope2, _xint2 = rate_cum_fit(_t2, _q2)
expect(_slope2, -_di2, tol={"rel": 0.05},
       name="fresh well: fitted slope ≈ -Di")
expect(_xint2, (_qi2 / _di2) * _DPM, tol={"rel": 0.02},
       name="fresh well: x-intercept ≈ (qi/Di)·30.44 (bbl)")

# Fresh cumulative: starts at 0, strictly increasing, matches trapezoidal.
# Trapezoid is bopd·months, so * 30.44 day/month to compare the volume in bbl.
_np2 = np.asarray(cumulative_production(_t2, _q2), dtype=float)
expect(len(_np2), len(_t2), name="fresh well: one cumulative point per sample")
expect(float(_np2[0]), 0.0, tol={"abs": 1e-9}, name="fresh well: cumulative starts at 0")
_np2_ref = np.concatenate([[0.0], np.cumsum((_q2[:-1] + _q2[1:]) / 2.0)]) * _DPM
expect(float(_np2[-1]), float(_np2_ref[-1]), tol={"rel": 1e-9},
       name="fresh well: cumulative matches trapezoidal recompute (bbl)")

# ── Independent slope/intercept recompute on the base well ───────────────
# Rebuild the polyfit from raw rate + cumulative so a hardcoded tuple fails.
# Slope is -Di (unit-agnostic); the x-intercept is a VOLUME, so * 30.44 -> bbl.
_qb = np.asarray(q_bopd, dtype=float)
_npb = np.concatenate([[0.0], np.cumsum((_qb[:-1] + _qb[1:]) / 2.0)])  # bopd·months
_s_ref, _i_ref = np.polyfit(_npb, _qb, 1)
expect(float(slope), float(_s_ref), tol={"rel": 1e-6},
       name="base slope matches independent polyfit(Np, q)")
expect(float(x_intercept_bbl), float(-_i_ref / _s_ref) * _DPM, tol={"rel": 1e-6},
       name="base x-intercept matches independent polyfit(Np, q)·30.44 (bbl)")

# ── Physical-relationship anchors ────────────────────────────────────────
# 1) Decline goes the right way: slope is negative (rate falls as Np grows).
expect_true(slope < 0, name="rate-cumulative slope is negative",
            hint="As cumulative production rises, the rate must fall.")
# 2) The x-intercept (EUR to q=0) exceeds whatever has actually been produced.
#    Both sides are volumes in bbl (anchor scaled by days/month to match).
expect_true(x_intercept_bbl > float(_npb[-1]) * _DPM,
            name="x-intercept (EUR to q=0) exceeds cumulative produced so far",
            hint="qi/Di is the volume at zero rate - still ahead of today's Np.")
# 3) Steeper decline (larger Di, same qi) -> smaller EUR-to-zero (qi/Di).
_steep = arps_exponential(t_months, qi_bopd, 0.20)
_, _xint_steep = rate_cum_fit(t_months, _steep)
expect_true(_xint_steep < x_intercept_bbl,
            name="steeper Di gives a smaller x-intercept (qi/Di)",
            hint="EUR-to-zero is qi/Di; doubling Di roughly halves it.")

# ── Plot grader: axes inspection only ────────────────────────────────────
_fig = plot_rate_cum(t_months, q_bopd)
expect_true(_fig is not None, name="plot_rate_cum returns a figure")
_axes = _fig.get_axes()
expect_true(len(_axes) >= 1, name="figure has at least one axes")
_ax = _axes[0]
# q vs Np needs both a scatter (collections) and a fitted line (lines).
expect_true(len(_ax.collections) >= 1 or len(_ax.lines) >= 1,
            name="figure has a scatter or line of q vs Np",
            hint="Scatter the data with ax.scatter and/or draw the fit with ax.plot.")
expect_true(len(_ax.get_xlabel()) > 0, name="x-axis (Np) is labeled")
expect_true(len(_ax.get_ylabel()) > 0, name="y-axis (q) is labeled")

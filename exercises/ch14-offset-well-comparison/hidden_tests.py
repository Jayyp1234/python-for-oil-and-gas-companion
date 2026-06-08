import numpy as np


# ── FRESH wells the visible tests never used: hand-computable minimum ────
# Three perfectly linear wells where the composite minimum is obvious in
# closed form. wellZ (depth/1200) is fastest everywhere, so the composite
# MUST equal depth/1200 elementwise. A hardcoded real-data curve cannot pass.
_d = DEPTH_GRID.copy()
_wellX = (_d, _d / 1000.0)
_wellY = (_d, _d / 800.0)
_wellZ = (_d, _d / 1200.0)
_fresh_comp = np.asarray(composite_best([_wellX, _wellY, _wellZ]))
_fresh_expected = _d / 1200.0          # independent closed form (no student call)
expect_true(np.allclose(_fresh_comp, _fresh_expected, atol=1e-6),
            name="fresh linear wells: composite == depth/1200 (fastest) elementwise",
            hint="composite_best takes the element-wise minimum across all wells.")

# interp_days on the fresh well must reproduce the closed form too.
expect_true(np.allclose(np.asarray(interp_days(_d, _d / 1000.0)), _d / 1000.0, atol=1e-6),
            name="interp_days reproduces a known linear curve")

# ── Independent recompute of the REAL composite WITHOUT composite_best ──
# Stack np.interp of each well onto DEPTH_GRID and take np.minimum.reduce by
# hand. This must match composite_curve to floating precision.
_stack = [
    np.interp(DEPTH_GRID, CURRENT_DEPTHS, CURRENT_DAYS),
    np.interp(DEPTH_GRID, OFFSET_DEPTHS, OFFSET_B_DAYS),
    np.interp(DEPTH_GRID, OFFSET_DEPTHS, OFFSET_C_DAYS),
    np.interp(DEPTH_GRID, OFFSET_DEPTHS, OFFSET_D_DAYS),
]
_ref_comp = np.minimum.reduce(_stack)
expect_true(np.allclose(np.asarray(composite_curve), _ref_comp, atol=1e-6),
            name="composite_curve matches an independent np.minimum.reduce recompute")
expect(float(composite_total), float(_ref_comp[-1]), tol={"abs": 1e-6},
       name="composite_total matches the independent recompute at TD")

# ── Physical relationships ──────────────────────────────────────────────
_comp = np.asarray(composite_curve, dtype=float)

# 1) Lower envelope: composite <= EVERY individual well at EVERY depth.
for _name, _days in [("current", CURRENT_DAYS), ("B", OFFSET_B_DAYS),
                     ("C", OFFSET_C_DAYS), ("D", OFFSET_D_DAYS)]:
    _well_curve = np.asarray(interp_days(OFFSET_DEPTHS, _days))
    expect_true(np.all(_comp <= _well_curve + 1e-9),
                name=f"composite is at or below well {_name} at every depth")

# 2) Monotonic: cumulative days only increase as you drill deeper.
expect_true(np.all(np.diff(_comp) >= -1e-9),
            name="composite_curve is monotonically non-decreasing in depth",
            hint="You never un-drill footage, so cumulative time can't go down.")

# 3) Savings is exactly current_total - composite_total, and non-negative.
expect(float(savings_days), float(current_total) - float(composite_total), tol={"abs": 1e-9},
       name="savings_days == current_total - composite_total exactly")
expect_true(savings_days >= 0.0,
            name="savings_days >= 0 (composite is never slower than the current well)")

# ── Fresh full-pipeline call with a re-ordered well list ────────────────
# time_savings on a list where the current well is NOT first must still give
# the same 5.5 days -- order independence of the minimum.
_reordered = [
    (OFFSET_DEPTHS, OFFSET_C_DAYS),
    (OFFSET_DEPTHS, OFFSET_D_DAYS),
    (CURRENT_DEPTHS, CURRENT_DAYS),
    (OFFSET_DEPTHS, OFFSET_B_DAYS),
]
_sav2 = time_savings((CURRENT_DEPTHS, CURRENT_DAYS), _reordered)
expect(float(_sav2), 5.5, tol={"abs": 1e-6},
       name="time_savings is order-independent (re-ordered well list still = 5.5)")

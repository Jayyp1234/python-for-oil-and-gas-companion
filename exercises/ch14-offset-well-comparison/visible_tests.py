import numpy as np

# The three functions exist.
expect_true(callable(interp_days), name="interp_days is a function")
expect_true(callable(composite_best), name="composite_best is a function")
expect_true(callable(time_savings), name="time_savings is a function")

# ── Shape: the composite spans the whole comparison grid ────────────────
expect_true(composite_curve is not None and len(composite_curve) == len(DEPTH_GRID),
            name="composite_curve has one value per DEPTH_GRID node (47)",
            hint="Return np.minimum.reduce over every well interpolated onto query_depths.")

# ── Totals: current well loses 2 days to stuck pipe, finishes at 24 ─────
expect(current_total, 24.0, tol={"abs": 0.01},
       name="current well total = 24.0 days",
       hint="It's the last value of the current well's interpolated curve.")

# ── Composite best at TD comes from the fastest offset (18.5 days) ──────
expect(composite_total, 18.5, tol={"abs": 0.01},
       name="composite best total = 18.5 days (fastest offset at TD)")

# ── Savings: 24.0 - 18.5 = 5.5 days ─────────────────────────────────────
expect(savings_days, 5.5, tol={"abs": 0.01},
       name="days saveable vs. composite best = 5.5",
       hint="savings_days = current_total - composite_total.")

# ── Lower envelope: composite is never slower than the current well ─────
_cur_curve = interp_days(CURRENT_DEPTHS, CURRENT_DAYS)
expect_true(np.all(np.asarray(composite_curve) <= _cur_curve + 1e-9),
            name="composite_curve <= current well's curve at every depth",
            hint="The composite is the minimum across wells, so it can't exceed any one of them.")

# ── Every well starts at day 0, depth 0 ─────────────────────────────────
expect(float(composite_curve[0]), 0.0, tol={"abs": 1e-9},
       name="composite_curve[0] == 0.0 (all wells spud at day 0)")

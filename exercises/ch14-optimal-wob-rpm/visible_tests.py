import numpy as np
import pandas as pd

# ── The two functions exist and the grid is populated ────────────────────
expect_true(callable(rop_grid), name="rop_grid is a function")
expect_true(callable(optimal_wob_rpm), name="optimal_wob_rpm is a function")
expect_true(grid.notna().values.sum() > 0,
            name="grid has populated (non-NaN) cells",
            hint="pd.cut both columns, groupby both bins, take mean ROP, unstack.")

# ── Consistency: the reported best_rop is the grid's maximum cell ────────
# The optimum the function reports must be the largest value actually in the
# table -- not a number invented on the side.
expect(best_rop, float(grid.max().max()), tol={"rel": 1e-6},
       name="best_rop equals the maximum cell of the grid",
       hint="optimal_wob_rpm should read the argmax cell off rop_grid.")

# ── For THIS generator the high-WOB / high-RPM corner wins ───────────────
# (a property of this interval's data -- compare the Interval edges as ints).
expect(int(best_wob.right), 45,
       name="winning WOB bin is (40, 45] -- its right edge is 45")
expect(int(best_wob.left), 40,
       name="winning WOB bin is (40, 45] -- its left edge is 40")
expect(int(best_rpm.right), 180,
       name="winning RPM bin is (160, 180] -- its right edge is 180")
expect(int(best_rpm.left), 160,
       name="winning RPM bin is (160, 180] -- its left edge is 160")

# ── Magnitude anchor: the sweet-spot mean ROP is ~80.6 ft/hr ─────────────
expect(best_rop, 80.6, tol={"abs": 2.0},
       name="sweet-spot mean ROP ~ 80.6 ft/hr",
       hint="High WOB and high RPM together give the fastest drilling here.")

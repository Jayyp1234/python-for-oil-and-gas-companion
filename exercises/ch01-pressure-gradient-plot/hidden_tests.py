import numpy as np
import matplotlib.pyplot as plt

# Depths must be evenly spaced at 1000 ft intervals.
depths_arr = np.asarray(depths, dtype=float)
diffs = np.diff(depths_arr)
expect_true(np.allclose(diffs, diffs[0]), name="depths are evenly spaced")
expect(float(diffs[0]), 1000.0, tol={"abs": 1e-9}, name="depth step is 1000 ft")

# Surface pressure must be zero for every mud weight (no fluid column at depth=0).
expect(float(np.asarray(pressure_8_5)[0]),  0.0, tol={"abs": 1e-9}, name="P_8.5 @ surface = 0")
expect(float(np.asarray(pressure_10_5)[0]), 0.0, tol={"abs": 1e-9}, name="P_10.5 @ surface = 0")
expect(float(np.asarray(pressure_14_0)[0]), 0.0, tol={"abs": 1e-9}, name="P_14.0 @ surface = 0")

# Heavier mud must always produce higher pressure at every depth - sanity check
# that the user didn't swap the labels.
expect_true(
    np.all(np.asarray(pressure_14_0) >= np.asarray(pressure_10_5)),
    name="P_14.0 ≥ P_10.5 at every depth",
)
expect_true(
    np.all(np.asarray(pressure_10_5) >= np.asarray(pressure_8_5)),
    name="P_10.5 ≥ P_8.5 at every depth",
)

# A plot was actually created.
expect_true(len(plt.get_fignums()) >= 1, name="A matplotlib figure was created")
ax = plt.gca()
expect_true(len(ax.lines) >= 3,
            name="Plot has at least 3 lines (one per mud weight)",
            hint="Did you call ax.plot() three times - once per mud weight?")

# Y-axis must be inverted (petroleum convention: depth increases downward).
ymin, ymax = ax.get_ylim()
expect_true(ymin > ymax,
            name="Y-axis is inverted (depth-down)",
            hint="Add ax.invert_yaxis() so depth increases downward.")

# Labels and legend must be populated - these are the things that make the
# chart readable to anyone who didn't write the code.
expect_true(len(ax.get_xlabel()) > 0, name="X-axis label is set")
expect_true(len(ax.get_ylabel()) > 0, name="Y-axis label is set")
expect_true(ax.get_legend() is not None,
            name="Legend is present",
            hint="Pass label='...' on each ax.plot() call and then call ax.legend().")

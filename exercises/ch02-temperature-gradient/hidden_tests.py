import numpy as np
import matplotlib.pyplot as plt

# °C conversion must apply (F - 32) × 5/9 element-wise.
temps_f_arr = np.asarray(temps_f, dtype=float)
temps_c_arr = np.asarray(temps_c, dtype=float)
expected_c = (temps_f_arr - 32) * 5 / 9
expect_true(np.allclose(temps_c_arr, expected_c, atol=1e-6),
            name="temps_c matches (F - 32) × 5/9 element-wise")

# Even spacing - 500 ft per step.
diffs = np.diff(np.asarray(depths, dtype=float))
expect_true(np.allclose(diffs, 500.0), name="depth step is 500 ft")

# A plot was created with at least one line.
expect_true(len(plt.get_fignums()) >= 1, name="figure was created")
ax = plt.gca()
expect_true(len(ax.lines) >= 1,
            name="plot has at least one line",
            hint="Did you call ax.plot(temps_f, depths)?")

# Y-axis must be inverted (depth-down).
ymin, ymax = ax.get_ylim()
expect_true(ymin > ymax,
            name="y-axis is inverted (depth-down)",
            hint="Add ax.invert_yaxis() so depth increases downward.")

# Axis labels populated.
expect_true(len(ax.get_xlabel()) > 0, name="x-axis label is set")
expect_true(len(ax.get_ylabel()) > 0, name="y-axis label is set")

# A 300 °F reference line should exist (or at least *some* horizontal line).
# matplotlib stores axhline as a Line2D with constant y-data.
horizontal_lines = [
    line for line in ax.lines
    if len(set(line.get_ydata())) == 1
]
expect_true(len(horizontal_lines) >= 1,
            name="a horizontal reference line exists",
            hint="Use ax.axhline(depth_300f, ...) to mark the 300 °F threshold.")

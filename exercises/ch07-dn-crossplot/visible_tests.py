import numpy as np
from matplotlib.collections import PathCollection

# `fig` is the Figure returned by make_crossplot(logs) in solution.py.
expect_true(hasattr(fig, "get_axes"), name="make_crossplot returned a Figure",
            hint="Return the Figure object (fig from plt.subplots).")

# Pick the data axes: the one holding the scatter (a colorbar axes has none).
_axes = [a for a in fig.get_axes()
         if any(isinstance(c, PathCollection) for c in a.collections)]
expect_true(len(_axes) >= 1, name="a scatter (PathCollection) exists on an axes",
            hint="Use ax.scatter(...), which creates a PathCollection.")
ax = _axes[0]

# A 1:1 reference line is a Line2D.
expect_true(len(ax.lines) >= 1, name="a 1:1 reference line is drawn",
            hint="ax.plot([0, 0.45], [0, 0.45], 'k--').")

# Axis labels set.
expect_true(len(ax.get_xlabel()) > 0, name="x-axis label set (PHID)")
expect_true(len(ax.get_ylabel()) > 0, name="y-axis label set (NPHI)")

# PHID column added and correct: definitional recompute, allclose.
expect_true("PHID" in logs.columns, name="PHID column added to logs",
            hint="logs['PHID'] = clip((2.65 - RHOB)/1.65, 0, 0.45).")
_phid_ref = np.clip((2.65 - logs["RHOB"].to_numpy()) / 1.65, 0.0, 0.45)
expect(logs["PHID"].to_numpy(), _phid_ref, tol={"abs": 1e-9},
       name="PHID = clip((2.65 - RHOB)/1.65, 0, 0.45)")

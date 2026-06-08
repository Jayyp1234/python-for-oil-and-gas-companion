import matplotlib.pyplot as plt

fig = plt.gcf()
axes = fig.get_axes()

# Track 2 (resistivity) must use log x-scale.
log_x_axes = sum(1 for ax in axes if ax.get_xscale() == "log")
expect_true(log_x_axes >= 1,
            name="at least one track uses log x-scale (the resistivity track)",
            hint="axes[1].set_xscale('log') for the resistivity panel.")

# Track 4 (water saturation) needs the green hydrocarbon fill via fill_betweenx.
# fill_betweenx adds a PolyCollection to the axes; check at least one panel has one.
from matplotlib.collections import PolyCollection
panels_with_fill = [ax for ax in axes if any(isinstance(c, PolyCollection) for c in ax.collections)]
expect_true(len(panels_with_fill) >= 1,
            name="some track has a fill_betweenx region (the HC pore-volume fill)",
            hint="ax.fill_betweenx(depth, sw, 1.0, color='green', alpha=0.3) on the Sw track.")

# Each of the four tracks has an x-axis label.
for i, ax in enumerate(axes[:4]):
    expect_true(len(ax.get_xlabel()) > 0,
                name=f"track {i} has an x-axis label set")

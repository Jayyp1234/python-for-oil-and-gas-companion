import matplotlib.pyplot as plt
from matplotlib.collections import PathCollection
from matplotlib.patches import Rectangle

fig = plt.gcf()
axes = fig.get_axes()

# Some panel must have a scatter (bubble map)
panel_with_scatter = any(
    any(isinstance(c, PathCollection) for c in ax.collections)
    for ax in axes
)
expect_true(panel_with_scatter,
            name="bubble map present (scatter on at least one panel)",
            hint="axes[1,1].scatter(lon, lat, s=oil/4, c=water_cut, cmap='RdYlGn_r')")

# Some panel has horizontal bars (Rectangle patches with width > height)
panel_with_barh = any(
    any(isinstance(p, Rectangle) and p.get_width() > p.get_height() and p.get_width() > 100
        for p in ax.patches)
    for ax in axes
)
expect_true(panel_with_barh,
            name="top-5 horizontal bar chart present",
            hint="axes[0,1].barh(top5['well'], top5['oil_bopd'])")

# Some panel has histogram-style bars (many small Rectangle patches)
panel_with_hist = any(
    sum(1 for p in ax.patches if isinstance(p, Rectangle)) >= 4
    for ax in axes
)
expect_true(panel_with_hist,
            name="water-cut histogram present (many bars)",
            hint="axes[1,0].hist(snapshot['water_cut'], bins=8)")

# A colorbar adds an extra axes - check for at least 5 total axes (4 panels + cbar).
expect_true(len(axes) >= 5,
            name="bubble map has a colorbar (figure has 5 axes total)",
            hint="fig.colorbar(sc, ax=axes[1, 1], label='Water cut')")

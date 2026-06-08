import matplotlib.pyplot as plt

ax = plt.gca()

# Y-axis inverted (highest at top)
ymin, ymax = ax.get_ylim()
expect_true(ymin > ymax,
            name="y-axis inverted (top well at the top)",
            hint="ax.invert_yaxis()")

# At least 10 horizontal bar patches
from matplotlib.patches import Rectangle
bars = [p for p in ax.patches if isinstance(p, Rectangle)]
expect_true(len(bars) >= 10, name="chart has at least 10 bars")

# Bars are colored - at least 2 distinct fill colors
fill_colors = {tuple(p.get_facecolor()) for p in bars[:10]}
expect_true(len(fill_colors) >= 2,
            name="bars use at least 2 distinct colors (water-cut bands)",
            hint="One color per water-cut band: green / amber / red.")

# Value labels (text annotations) are on the chart
texts_with_bopd = [t for t in ax.texts if "bopd" in t.get_text().lower()]
expect_true(len(texts_with_bopd) >= 5,
            name="value labels with 'bopd' present (at least 5)",
            hint="Loop bars and ax.text(bar.get_width() + 30, ..., f'{rate:,} bopd').")

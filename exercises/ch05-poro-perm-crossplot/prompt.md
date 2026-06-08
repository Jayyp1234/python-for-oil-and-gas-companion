A **porosity-permeability crossplot** is the most-printed petrophysical
chart in the world. Each plug is a dot; permeability lives on a log
scale because it spans orders of magnitude even within one zone.

The starter gives you 60 core plugs split across **two zones** with
different rock-quality:

- **Zone A**: clean sandstone (higher porosity, much higher perm)
- **Zone B**: silty sandstone (lower porosity, more tortuous flow)

Build the crossplot:

1. `ax.scatter` the points with **two colours** (one per zone) and a
   `label` for each so the legend identifies them.
2. **Log y-axis** for permeability (`ax.set_yscale("log")`).
3. Axis labels (`"Porosity (v/v)"`, `"Permeability (mD)"`), title,
   legend, light grid.

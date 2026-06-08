Build a **single-page field report**, the kind a production manager
prints out at the end of every month and sticks on the wall, combining
four of the chart types from this chapter into one figure.

The starter provides a 36-month history for 8 wells (`hist`) plus a
snapshot DataFrame (`snapshot`) of latest rates and water cuts.

Build a `2×2` figure with:

1. **`axes[0, 0]`: field oil trend.** Sum oil rate by month across all
   wells; plot total field rate over time.
2. **`axes[0, 1]`: top 5 wells by current rate** as a horizontal bar
   chart. Sort `snapshot` descending and take `head(5)`. Invert the
   y-axis.
3. **`axes[1, 0]`: water-cut distribution** across the field as a
   `ax.hist` of `snapshot["water_cut"]`.
4. **`axes[1, 1]`: bubble map** of the field: `ax.scatter(lon, lat,
   s=oil_bopd/4, c=water_cut, cmap="RdYlGn_r")`.

Add a `fig.suptitle("...")`, axis labels on each panel, and a colorbar
on the bubble map.

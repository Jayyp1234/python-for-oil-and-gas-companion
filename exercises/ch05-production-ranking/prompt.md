Build a **horizontal bar chart** ranking the **top 10** wells in a 12-well
field by current oil rate. Horizontal bars beat vertical when well names
get long; labels never collide.

The starter provides a DataFrame `wells` with `well` and `oil_bopd`.

Required:

1. **Sort** by `oil_bopd` descending and take the **top 10** into a new
   DataFrame `top10`.
2. Plot horizontal bars (`ax.barh`).
3. **Color** each bar based on water cut: green for `water_cut < 0.50`,
   amber for `0.50–0.75`, red for `> 0.75`.
4. **Invert the y-axis** so the highest-rate well sits at the top of
   the chart.
5. Add x-label, title, and value labels on the right side of each bar
   (e.g. `"1,842 bopd"`).

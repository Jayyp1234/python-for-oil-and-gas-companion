The starter builds a `production` dictionary: four wells, each with twelve
months of `oil_bopd`, `water_bwpd`, and `gas_mscfd` (gas in **thousand**
scf/day) stored as parallel lists.

Write three functions, then build a comparison figure.

1. `water_cut(oil_bopd, water_bwpd)`: fraction of liquid that is water:
   `water / (oil + water)`. Return `0.0` if both are zero (a shut-in well
   has no water cut, not a divide-by-zero).
2. `gor(oil_bopd, gas_mscfd)`: gas–oil ratio in **scf/bbl**:
   `gas_mscfd × 1000 / oil_bopd`. Return `0.0` if `oil_bopd` is zero.
3. `first_month_wc_above(well_data, threshold=0.5)`: the **1-based month
   number** in which this well's water cut first reaches `threshold`, or
   `None` if it never does. `well_data` is one well's dict (with
   `oil_bopd` and `water_bwpd` lists). Crossing 50 % water cut is a classic
   "the well is watering out" milestone.

Then build a `2×2` matplotlib figure (`plt.subplots(2, 2, ...)`) with one
**line per well** in each panel: oil rate, water rate, GOR, and water cut
over the twelve months. Label the axes and add a legend.

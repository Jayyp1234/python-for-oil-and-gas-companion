The starter builds a **long-format** DataFrame `df`, one row per well per
month, with `oil_bopd`, `water_bwpd`, `gas_mscfd`, and `fwhp_psi` for four
wells over twelve months. Long format is how production data actually lives
in a database, and it's what `groupby` and per-well plotting expect.

Two parts:

1. `add_derived(df)`: return a **copy** of `df` with two new columns:
   - `water_cut` = `water_bwpd / (oil_bopd + water_bwpd)`
   - `gor` = `gas_mscfd × 1000 / oil_bopd` (scf/bbl)

2. Build a `2×2` matplotlib figure (`plt.subplots(2, 2, ...)`) with one
   **line per well** in each panel: oil rate, water cut, GOR, and flowing
   wellhead pressure over time. Loop the wells, filter `df` to each, and
   plot. Label the axes and add a legend.

Work off the derived frame for the water-cut and GOR panels. Keeping the
derivation in one function (rather than recomputing inline per panel) is
the habit that keeps a dashboard honest.

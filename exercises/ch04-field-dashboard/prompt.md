The capstone: the single-page field summary a production manager presents at
the monthly review. The starter builds a 24-month, five-well history `df`
(`well`, `month`, `oil_bopd`, `water_bwpd`, `gas_mscfd`).

Write two functions, then assemble the figure.

1. `latest_summary(df)`: one row per well for the **latest** month, with
   columns: `well`, `oil_bopd`, `water_bwpd`, `gas_mscfd`, `water_cut`
   (`water / (oil + water)`), `gor` (`gas × 1000 / oil`), and
   `mom_oil_change` (latest month's oil minus the previous month's). Return
   a DataFrame.
2. `field_total(summary)`: a dict with the field-wide `oil_bopd`,
   `water_bwpd`, and `gas_mscfd` (the column sums, as ints).

Then build a `2×3` matplotlib figure (`plt.subplots(2, 3, ...)`) that
includes at least: a **stacked bar** of each well's oil contribution, a
**line** of field water cut over the 24 months, and a **scatter** of oil
rate vs. water cut for the latest month. Add a `fig.suptitle`. This is the
deliverable that separates a data-literate engineer from one chained to a
spreadsheet.

A missing month in a production series is not nothing: it's a workover, a
shut-in, a facility outage, or a reporting failure, and it quietly breaks any
decline fit or cumulative you run across it. So you find the gaps explicitly.

The starter gives monthly `prod` data where some wells are missing months.
Write `find_production_gaps(df, well_col, date_col)` that returns a DataFrame
with one row per gap and columns `<well_col>`, `gap_start`, `gap_end`,
`gap_months`:

1. For each well, build the **expected** monthly range from its first to its
   last reported month (`pd.date_range(..., freq="MS")`).
2. Find the months in that range with no record.
3. Collapse runs of consecutive missing months into a single gap:
   `gap_start` = first missing month, `gap_end` = last missing month of the
   run, `gap_months` = how many months it spans.

A well with continuous reporting contributes no rows.

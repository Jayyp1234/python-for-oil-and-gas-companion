This is the function you write once and run on every production export you
ever receive. Raw monthly data arrives with the same handful of problems:
a digit transposed into a **negative rate**, the same well-month exported
**twice**, and a **meter failure** leaving a blank. You clean it and you
report exactly what you changed; a silent cleaner is a liability.

The starter gives `records` (a list of monthly dicts with `well_id`, `date`,
`oil_bopd`, `water_bwpd`, `gas_mscfd`, `days_on`) carrying all three faults.

Write `load_and_clean_production(records)` that returns `(df, summary)`:

1. Build a DataFrame and parse `date` to datetime.
2. Drop duplicate `well_id`+`date` rows (keep the first).
3. Replace any **negative** rate (oil/water/gas) with `NaN`. You can't have
   negative flow; flag it, don't trust it.
4. Sort by well then date, and add:
   - `water_cut` = `water_bwpd / (oil_bopd + water_bwpd)`
   - `cum_oil_bbl` = per-well cumulative oil **volume** = `(oil_bopd ×
     days_on)` summed down the well (a rate × days is a volume).
5. Return `df` and a `summary` dict with `n_input`, `n_duplicates_removed`,
   `n_negative_fixed`, and `n_missing` (count of remaining NaN in oil+water).

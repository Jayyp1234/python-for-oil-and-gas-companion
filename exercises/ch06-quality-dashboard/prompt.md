The capstone: one function you run on any production export to decide whether
it's fit to use. The starter builds a realistic field dataset carrying every
fault from this chapter: a negative rate, a meter-failure blank, a duplicated
export row, a reporting gap, and a spike.

Write `data_quality_report(df)` returning a dict with:

- `n_records`: total rows
- `date_range`: `(min_date, max_date)`
- `missing_by_col`: `{"oil_bopd": n, "water_bwpd": n}` (NaN counts)
- `n_impossible`: rows with a negative oil or water rate
- `n_duplicates`: repeated `well_id`+`date` rows (extra copies)
- `gaps_total`: total missing reporting months across all wells
- `outliers_total`: per-well oil readings beyond 3σ
- `readiness_score`: **percent of records free of any *hard* fault**
  (missing **or** impossible **or** duplicate). Outliers and gaps are flagged
  for review but don't fail a record; a workover spike is real data.

A readiness score and a one-line fault breakdown is what tells a team in five
seconds whether to trust the dataset or send it back.

Real production data arrives messy. Sensors drop out. Manual entries
contain typos. Operators sometimes report a rate that's physically
impossible. A monthly production review pipeline takes that raw dump and
turns it into a clean, analysable table, without ever touching the
original records.

You are given a 12-row DataFrame `raw` covering 4 wells over 3 months,
with these data-quality issues:

- One **negative** oil rate (sensor error)
- One **physically impossible** oil rate above 8,000 bopd (data entry typo)
- Two **missing** oil values (sensor dropout)

Build a function `clean_production(raw: pd.DataFrame) -> pd.DataFrame`
that returns a *new* DataFrame `clean` (does not mutate `raw`) and:

1. Replaces oil rates that are negative or > 8,000 with `NaN`.
2. Sorts by `well` then `date`.
3. Within each well, **linearly interpolates** the NaN oil values
   (use `groupby("well")` + `transform` + `interpolate`).
4. Adds derived columns:
   - `total_liquid_bpd = oil_bopd + water_bwpd`
   - `water_cut_pct = water_bwpd / total_liquid_bpd * 100` (rounded to
     1 decimal)

Then call your function on `raw` and store the result in `clean`.

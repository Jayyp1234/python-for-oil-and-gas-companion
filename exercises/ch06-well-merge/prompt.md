Production data and well headers live in separate systems. The production
database has rates by well and month; the well-master has location, operator,
spud date. To rank wells, map the field, or do anything spatial, you join
them. Then you allocate: who's actually carrying the field?

The starter gives a `headers` DataFrame (`well`, `field`, `lat`, `lon`,
`operator`) and a `prod` DataFrame (`well`, `date`, `oil_bopd`, `days_on`).
Write four functions:

1. `merge_well_data(headers, prod)`: left-join the header columns onto every
   production row (merge on `well`).
2. `field_monthly_oil(prod)`: total field oil rate per month
   (`groupby("date")["oil_bopd"].sum()`), a Series indexed by date.
3. `well_contribution(prod)`: a DataFrame with one row per well: its
   `cum_oil_bbl` (cumulative oil **volume** = Σ `oil_bopd × days_on`) and its
   `pct_of_field` (% of total field volume), **sorted by volume descending**.
4. `top_producer(prod)`: the well with the most cumulative oil.

This contribution table is the first slide of every field review.

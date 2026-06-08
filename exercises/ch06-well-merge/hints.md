# Hints

## Hint 1

`prod.merge(headers, on="well", how="left")` attaches the header columns to
every production row. A left join keeps all production rows even if a header
is missing.

## Hint 2

Field rate per month is `prod.groupby("date")["oil_bopd"].sum()`. For
cumulative *volume* per well, multiply rate by `days_on` first, then group:
`(prod["oil_bopd"]*prod["days_on"]).groupby(prod["well"]).sum()`.

## Hint 3

Build the contribution frame from that grouped volume, add `pct_of_field =
100 * cum / cum.sum()`, then `sort_values("cum_oil_bbl", ascending=False)`.
`top_producer` is just the first row's `well` after sorting.

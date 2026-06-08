# Hints

## Hint 1

The allocated totals per month are `allocated.groupby("month")
oil_bopd"].sum()` (a Series indexed by month). The fiscal totals are
`fiscal.set_index("month")["fiscal_oil_bopd"]`. Dividing the two (fiscal /
allocated) aligns on the month index automatically.

## Hint 2

In `reconcile`, start with `out = allocated.copy()`. Map each row's month
to its factor with `out["month"].map(factor)`, then multiply by
`out["oil_bopd"]`.

## Hint 3

Sanity check: `reconciled.groupby("month")["reconciled_oil_bopd"].sum()`
should equal the fiscal totals exactly. Because every well in a month is
scaled by the same factor, the wells' relative shares don't change.

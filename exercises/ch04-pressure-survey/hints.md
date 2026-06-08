# Hints

## Hint 1

Filter to the well and sort by date. Turn the dates into a numeric x-axis
with `(d["date"] - d["date"].iloc[0]).dt.days / DAYS_PER_MONTH` (months
since the first survey.

## Hint 2

`np.polyfit(months, d["sbhp_psi"], 1)` returns `[slope, intercept]`. The
slope *is* the decline rate in psi/month (it comes out negative).

## Hint 3

`fastest_depleting`: build `{well: rate}` for every well and return
`min(rates, key=rates.get)` (most negative). For
`months_to_abandonment`, take the last sorted `sbhp_psi` and compute
`(p_abandon - latest) / rate`.

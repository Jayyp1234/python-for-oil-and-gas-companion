# Hints

## Hint 1

Build `auto_dca` first; `portfolio` just calls it 20 times. Coerce the
inputs to float arrays, then fit the hyperbolic model:
`popt, _ = curve_fit(arps_hyperbolic, t, q, p0=[q[0], 0.1, 0.5], bounds=...)`.
The bounds matter: keep `Di > 0` and `0 < b < 1` (e.g. upper bound `b = 0.999`)
so the hyperbolic EUR stays finite. Unpack `qi, Di, b = popt`.

## Hint 2

Compute the EUR with the *same* function the grader uses, then convert to
barrels: `eur_hyperbolic` returns *bopd·months* (rate is per-day, time is
per-month), so `eur_bbl = eur_hyperbolic(qi_bopd, di_per_month, b_factor,
q_abandon_bopd) * DAYS_PER_MONTH` (with `DAYS_PER_MONTH = 30.44`).
Return the four-key dict `{"qi_bopd", "di_per_month", "b_factor", "eur_bbl"}`
with plain floats. In `portfolio`, copy each fit dict and tag on the well's
`name` so `summary` rows are self-describing and stay in input order.

## Hint 3

Roll up the portfolio: `total_eur_bbl = sum(r["eur_bbl"] for r in summary)`
and `ranking = sorted(summary, key=lambda r: r["eur_bbl"], reverse=True)`.
Return `{"summary", "total_eur_bbl", "ranking"}` and set
`result = portfolio(WELLS)`. For the figure use
`fig, axes = plt.subplots(1, 2, figsize=(14, 5))`: `axes[0].bar(...)` of the
per-well `eur_bbl`, `axes[1].hist(...)` of the fitted `b_factor`; label both
axes on both panels.

# Hints

## Hint 1

Start with the true target. The 60-month history was *generated* from known
params, so the answer every forecast is chasing is just
`eur_hyperbolic(2000, 0.12, 0.70, 20) * DAYS_PER_MONTH`. (Rates are bopd and
time is per-month, so `eur_hyperbolic` returns `bopd*months`; multiply by
`DAYS_PER_MONTH = 30.44` for bbl.) Store that in `true_eur_bbl`. Each windowed
fit's job is to land back on this number.

## Hint 2

Inside `fit_eur_for_length`, slice **only the first `n_months`** of the inputs:
`t_n = np.asarray(t, float)[:n_months]` and `q_n = np.asarray(q, float)[:n_months]`.
Then fit with `curve_fit(arps_hyperbolic, t_n, q_n, p0=[q_n[0], 0.1, 0.5],
bounds=([1e-6, 1e-9, 1e-6], [1e7, 10.0, 0.999]))`. The upper bound `b < 0.999`
keeps the hyperbolic EUR finite. Unpack `qi_fit, di_fit, b_fit = popt`.

## Hint 3

Return `eur_hyperbolic(qi_fit, di_fit, b_fit, q_abandon) * DAYS_PER_MONTH` from
`fit_eur_for_length`. Then `eur_by_length` is a one-liner dict comprehension:
`{n: fit_eur_for_length(t, q, n) for n in lengths}`. Finally set
`eur_by_n = eur_by_length(t_months, q_bopd, LENGTHS)`. On this clean data every
window recovers the truth, but notice that the moment you add noise, the
12-month fit drifts far from the answer the full 60 months gives.

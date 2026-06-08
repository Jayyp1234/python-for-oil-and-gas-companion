# Hints

## Hint 1

`curve_fit` returns `(popt, pcov)` where `popt` is the array of best-fit
parameters in the order your model function declares them. For
`arps_exponential(t, qi, Di)` that's `popt = [qi, Di]`; unpack and cast to
`float`. For the hyperbolic fit, pass `bounds=([0, 0, 1e-6], [1e5, 5, 1])`
so the optimiser keeps `b_factor` strictly inside `(0, 1)`. That's what
makes the EUR integral converge.

## Hint 2

`rmse` is one line: square the residuals, average, square-root.
`np.sqrt(np.mean((np.asarray(model_q) - np.asarray(q)) ** 2))`. Build each
model's rate vector by calling the Arps function with the *fitted*
parameters at the same `t`, e.g. `arps_exponential(t, qi, Di)`, then feed
that to `rmse` against the observed `q`.

## Hint 3

In `compare`: fit both models, compute both RMSEs, then convert each fit to
an EUR with the matching closed form. The `eur_*` functions return
`bopd·months`, so multiply by `DAYS_PER_MONTH` to report bbl:
`eur_exp_bbl = eur_exponential(qi_e, di_e, q_abandon_bopd) * DAYS_PER_MONTH`
and `eur_hyp_bbl = eur_hyperbolic(qi_h, di_h, b_h, q_abandon_bopd) * DAYS_PER_MONTH`.
Return the dict with keys `rmse_exp`, `rmse_hyp`, `eur_exp_bbl`, `eur_hyp_bbl`
(RMSE stays unscaled), then set `result = compare(T, Q12)`. Sanity check: the
hyperbolic RMSE should come out far lower (~1 bopd vs ~10 bopd) and its EUR higher.

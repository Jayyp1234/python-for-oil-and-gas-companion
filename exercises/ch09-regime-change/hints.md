# Hints

## Hint 1

Both functions do the same three steps: fit a hyperbolic with
`curve_fit`, unpack the fitted `(qi, Di, b)`, and feed them to the embedded
`eur_hyperbolic(qi, Di, b, Q_ABANDON_BOPD)`. That returns `bopd*months`, so
multiply by `DAYS_PER_MONTH` to report the EUR in bbl. Give `curve_fit` a
sensible starting guess, e.g. `p0=[q_bopd[0], 0.1, 0.5]`. The only difference
between the two functions is **which slice of the data** you fit.

## Hint 2

For `fit_single`, fit `arps_hyperbolic` to the entire `t_months` / `q_bopd`
arrays. For `fit_segmented`, keep only the rows at or after the break:
`mask = t_months >= break_month`, then shift time to local coordinates
`tau = t_months[mask] - break_month` so the segment starts at `tau = 0`, and
fit `(tau, q_bopd[mask])`. Bounding `b` to `(0, 1)`, e.g.
`bounds=([0, 1e-6, 1e-3], [1e7, 5, 0.999])`, keeps the hyperbolic EUR finite.

## Hint 3

```python
def fit_single(t_months, q_bopd):
    popt, _ = curve_fit(arps_hyperbolic, t_months, q_bopd,
                        p0=[q_bopd[0], 0.1, 0.5],
                        bounds=([0, 1e-6, 1e-3], [1e7, 5, 0.999]), maxfev=200000)
    qi, Di, b = popt
    return eur_hyperbolic(qi, Di, b, Q_ABANDON_BOPD) * DAYS_PER_MONTH

def fit_segmented(t_months, q_bopd, break_month=36):
    mask = np.asarray(t_months) >= break_month
    tau = np.asarray(t_months)[mask] - break_month
    q_seg = np.asarray(q_bopd)[mask]
    popt, _ = curve_fit(arps_hyperbolic, tau, q_seg,
                        p0=[q_seg[0], 0.1, 0.5],
                        bounds=([0, 1e-6, 1e-3], [1e7, 5, 0.999]), maxfev=200000)
    qi, Di, b = popt
    return eur_hyperbolic(qi, Di, b, Q_ABANDON_BOPD) * DAYS_PER_MONTH
```

The single fit, anchored by the gentle months 0–35, over-states reserves; the
segmented fit reads the steeper post-break decline and lands far lower.

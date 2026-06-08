# Hints

## Hint 1

You never touch `t_months` for the math; that is the whole point of a
rate-cumulative plot. The cumulative is the area under the rate curve. With
monthly samples, the trapezoid between two consecutive rates is their average,
and the running cumulative is the cumulative sum of those trapezoids, prepended
with a `0.0` so the first sample has produced nothing. But `q` is bopd
(bbl/DAY) while the steps are months, so the sum is in `bopd·months`: multiply
by `DAYS_PER_MONTH = 30.44` to get a volume in barrels:

```python
q = np.asarray(q_bopd, dtype=float)
np_bbl = np.concatenate([[0.0], np.cumsum((q[:-1] + q[1:]) / 2.0)]) * DAYS_PER_MONTH
```

## Hint 2

For exponential decline, `q = qi - Di·Np`, a straight line in `Np`. Keep the
slope a per-month rate by fitting `q` against the **raw** `bopd·months`
cumulative: `np.polyfit(cum, q, 1)` returns `(slope, intercept)`, and `slope`
comes out near `-di_per_month` (do **not** scale it). The line crosses `q = 0`
at `cum = -intercept / slope`, a volume in `bopd·months`; multiply by
`DAYS_PER_MONTH` to get `x_intercept_bbl`. It should land near
`qi_bopd / di_per_month * DAYS_PER_MONTH`: the EUR in barrels down to zero rate.

## Hint 3

For the plot, put **Np on the x-axis and q on the y-axis**. Scatter the data
points with `ax.scatter(np_bbl, q_bopd)` and overlay the fitted straight line
with `ax.plot(np_bbl, slope * np_bbl + intercept)`. Label both axes
(`ax.set_xlabel(...)`, `ax.set_ylabel(...)`) and `return fig`. Finally call the
three functions on OD-014 and assign `np_bbl`, `slope`, `x_intercept_bbl`, and
`fig` at the top level.

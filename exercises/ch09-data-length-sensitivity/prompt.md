## Exercise 9.3: Sensitivity to Data Length
Take the 60-month synthetic dataset from this chapter. Fit a hyperbolic model using only the first 12 months, then 24, then 36, then all 60. How do the fitted parameters ($q_i$, $D_i$, $b$) and EUR change as more data becomes available? Plot EUR vs. months of data used. What does this tell you about forecasting early in a well's life?

---

OML 58 well **OD-014** is a fresh hyperbolic producer. To study how reliable an
early forecast is, we use a clean, **noise-free** 60-month synthetic history
generated from *known* truth: `qi_bopd = 2000`, `di_per_month = 0.12`,
`b_factor = 0.70`. Because the truth is known, we can measure exactly how far an
EUR estimate built from only the first few months strays from the answer the
full history eventually gives.

```python
t_months = np.arange(60)
q_bopd   = arps_hyperbolic(t_months, 2000.0, 0.12, 0.70)
```

The abandonment rate is `q_abandon_bopd = 20`. The true EUR (from the known
params, via `eur_hyperbolic`) is the target every forecast is trying to hit.

Write two functions:

Units: `qi` is in **bopd** (bbl/day) and `t`/`Di` are **per-month**, so
`eur_hyperbolic` returns `bopd*months`. Multiply by `DAYS_PER_MONTH = 30.44` to
report EUR in **bbl** (the book's own day/month convention).

1. **`fit_eur_for_length(t, q, n_months, q_abandon=20)`**: fit `arps_hyperbolic`
   to only the **first `n_months`** of `(t, q)` with `scipy.optimize.curve_fit`,
   then return the EUR (bbl) computed from the fitted parameters via
   `eur_hyperbolic(...) * DAYS_PER_MONTH`. Use a sensible initial guess
   (e.g. `p0=[q[0], 0.1, 0.5]`) and constrain `0 < b < 1` so the EUR stays finite.

2. **`eur_by_length(t, q, lengths)`**: return a **dict** mapping each `n` in
   `lengths` to `fit_eur_for_length(t, q, n)`.

Then build the study for `OD-014` over `LENGTHS = [12, 24, 36, 60]` and store the
result dict in **`eur_by_n`**. Also store the true-param EUR in **`true_eur_bbl`**.

The lesson: on a clean hyperbolic well even a short window recovers the truth,
but the moment real data carries noise, a 12-month forecast is far less trustworthy
than one built on the full 60 months; early forecasts are unreliable.

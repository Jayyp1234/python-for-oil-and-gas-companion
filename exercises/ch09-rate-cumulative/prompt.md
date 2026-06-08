On **OML 58** the well **OD-014** has clean monthly allocated oil rates, but
the production-database **dates are a mess**: meters tripped, allocation runs
were re-stamped, and the calendar column is unreliable. A rate-*time* decline
fit needs trustworthy dates; a rate-*cumulative* plot does not.

The trick: for **exponential** decline, the rate is a perfectly straight line
in cumulative production. From

$$q(t) = q_i\,e^{-D_i t}, \qquad N_p(t)=\int_0^t q\,dt = \frac{q_i - q(t)}{D_i}$$

you can eliminate time and get

$$\boxed{\,q = q_i - D_i\,N_p\,}$$

So a plot of **q against Np** is a straight line whose **slope is $-D_i$** and
whose **x-intercept ($q\!=\!0$) is $q_i/D_i = $ EUR down to zero rate**. No dates
required: only rate and the running cumulative.

**Mind the units.** The rate `qi_bopd` is in **bbl/DAY** (bopd) but `t` and
`D_i` are **per-MONTH**, so the monthly trapezoid of `q` comes out in
`bopd·months`, not barrels. To report a **volume in bbl**, the cumulative
array and the x-intercept EUR: multiply by `DAYS_PER_MONTH = 30.44` (the book's
convention). The **slope stays $-D_i$**, a per-month rate that is unit-agnostic,
so do **not** scale it.

You are given the synthetic stream for OD-014 (`qi_bopd = 1500`,
`di_per_month = 0.10`, 36 monthly points). Write three functions:

1. `cumulative_production(t_months, q_bopd)` → a NumPy array `np_bbl` of the
   running cumulative produced at each sample, **in barrels**. Use the **monthly
   trapezoidal** rule so the first point is `0.0` and each later point adds the
   trapezoid between consecutive rates, then convert `bopd·months → bbl` with
   `* DAYS_PER_MONTH`. (Hint:
   `np.concatenate([[0.0], np.cumsum((q[:-1] + q[1:]) / 2.0)]) * DAYS_PER_MONTH`.)

2. `rate_cum_fit(t_months, q_bopd)` → the tuple `(slope, x_intercept_bbl)` from
   a straight-line fit of **q vs the `bopd·months` cumulative** with
   `np.polyfit(...)`. The `slope` should land near `-di_per_month` (unscaled);
   the `x_intercept_bbl` (where the fitted line crosses `q = 0`, converted to
   barrels) should land near `qi_bopd / di_per_month * DAYS_PER_MONTH`.

3. `plot_rate_cum(t_months, q_bopd)` → build a matplotlib figure with **Np on
   the x-axis and q on the y-axis** (scatter the data points and draw the fitted
   straight line), label both axes, and return the figure.

Then run all three on OD-014 and store `np_bbl`, `(slope, x_intercept_bbl)`, and
the figure.

> **Think about it:** the x-intercept is EUR to *zero* rate. A real abandonment
> rate `q_abandon_bopd > 0` lands the recoverable volume a little to the left of
> it. Why is the rate-cumulative line still the cleaner read on EUR when your
> production dates can't be trusted?

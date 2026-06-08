## Exercise 9.5: Modified Hyperbolic Implementation
A shale gas well has $b = 1.4$ from a standard hyperbolic fit. Implement the Modified Hyperbolic model with $D_{min}$ values of 0.3%, 0.5%, and 1.0% per month. Compare the EUR from each $D_{min}$ assumption. Why is the choice of $D_{min}$ so consequential for unconventional reserves?

---

Shale well **OD-014** on OML 58 was fit with a standard Arps **hyperbolic**
decline and came back with `b_factor = 1.4`, a value greater than 1. That is
physically common for transient-flow unconventional wells, but it breaks the
reserves math: the closed-form hyperbolic EUR

$$\text{EUR} = \frac{q_i^{\,b}}{D_i\,(1-b)}\Big(q_i^{\,1-b} - q_{ab}^{\,1-b}\Big)$$

**diverges for $b \ge 1$** (the $1-b$ term flips sign and the well never stops
declining fast enough). You cannot book infinite reserves. The industry fix is
the **modified hyperbolic** model: the well declines hyperbolically until its
instantaneous decline rate falls to a terminal floor $D_{min}$, then switches to
**exponential** decline at $D_{min}$ forever after. The exponential tail makes
the integral converge, so EUR is finite, and the value of $D_{min}$ you assume
controls how much you book.

The well parameters: `qi_bopd = 3000` (bbl **per day**), `di_per_month = 0.30`,
`b_factor = 1.4`. Time `t` and the decline rates are **per month**.

Your tasks (the Arps + `modified_hyperbolic` functions are embedded; do not
re-derive them):

1. Write `eur_modified(qi, Di, b, Dmin, q_abandon=10.0, t_max=3000)`.
   - Build a fine monthly time grid `t = np.linspace(0, t_max, ...)` (use at
     least a few thousand points for a smooth integral). Make `t_max` long
     enough that the rate actually falls below `q_abandon` for every `Dmin`:
     the integral should be *abandonment-limited*, not chopped off by the
     window. (A 0.3%/month tail takes a long time to die; `t_max = 3000`
     months is comfortably sufficient.)
   - Evaluate rate with `modified_hyperbolic(t, qi, Di, b, Dmin)`.
   - **Numerically integrate** the producing portion only: keep the points
     where `q >= q_abandon` and integrate them with `np.trapz(q_keep, t_keep)`.
   - `q` is in **bbl/day** but `t` is in **months**, so the trapz area is in
     `bopd·months`. Multiply by `DAYS_PER_MONTH = 30.44` to convert to barrels
     and return the cumulative volume in **bbl** as `eur_bbl`.

2. Write `compare_dmin(qi, Di, b, dmin_list)` returning a **dict** mapping each
   `Dmin` to its `eur_bbl` (`{dmin: eur_modified(qi, Di, b, dmin)}`).

3. Call `compare_dmin(3000, 0.30, 1.4, [0.003, 0.005, 0.01])` and store it in
   `eur_by_dmin` (the three $D_{min}$ values are 0.3%, 0.5%, and 1.0% per month).

> **Think about it:** a lower terminal decline $D_{min}$ means a flatter, longer
> tail: more booked barrels (roughly 2–3 million bbl here once converted to
> barrels). Confirm the standard `eur_hyperbolic(3000, 0.30, 1.4, 10)` returns
> `nan` (its $b \ge 1$ guard), and that every modified EUR is a finite number.
> Why is the $D_{min}$ assumption one of the most litigated numbers in
> unconventional reserves reporting?

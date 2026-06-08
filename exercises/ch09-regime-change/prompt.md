## Exercise 9.7: Detecting a Change in Decline
Take the 60-month synthetic dataset and modify it: after month 36, increase the decline rate by 50% (simulating water breakthrough or mechanical failure). Fit a single hyperbolic model to the full dataset, then fit two separate models (months 1–36 and 37–60). Compare the EUR estimates. What does this tell you about the importance of identifying regime changes before fitting?

---

OML 58 well **OD-047** produced cleanly for three years, then something
changed. Around month 36 a water-handling upgrade went offline and the
effective decline rate jumped by **50%**: the kind of mechanical or
reservoir event (water breakthrough, a failing ESP) that quietly rewrites a
forecast. The reserves team must decide how much oil this well will still
make. If they fit a *single* Arps curve to all 60 months, the gentle
early-life data anchors the model and it badly **over-states** the
remaining reserves. Fitting only the **post-break** behaviour tells the
honest story.

A 60-month rate history `q_bopd` (one point per month, `t_months = 0..59`)
is already defined for you:

- Months 0–35: hyperbolic decline, `qi_bopd = 2500`, `di_per_month = 0.10`,
  `b_factor = 0.6`.
- At `break_month = 36` the decline steepens by 50% (the post-break segment
  is a fresh hyperbolic carried on from the month-35 rate with
  `di_per_month * 1.5`, same `b_factor`).

Use an abandonment rate of `q_abandon_bopd = 20` throughout. Rates `qi` are in
**bopd** and time `t` (with `Di`) is in **months**, so `eur_hyperbolic` returns
`bopd*months`: multiply by `DAYS_PER_MONTH = 30.44` to report the EUR as a true
volume in **bbl** (the book's own convention). Write two functions, each of
which fits a hyperbolic with `scipy.optimize.curve_fit` and returns an EUR (in
bbl) via the embedded `eur_hyperbolic`:

- `fit_single(t_months, q_bopd) -> eur_bbl`
  Fit **one** hyperbolic to the full 0–59 history and return its EUR.

- `fit_segmented(t_months, q_bopd, break_month=36) -> eur_bbl`
  Fit a hyperbolic to **only** the post-break segment (`t_months >=
  break_month`), using local time `tau = t_months - break_month` so the
  segment starts at `tau = 0`. Return the EUR of that post-break model.

Then call both on the provided series and store the results:

```python
eur_single_bbl    = fit_single(t_months, q_bopd)
eur_segmented_bbl = fit_segmented(t_months, q_bopd, break_month=36)
```

The lesson: **identify regime changes before you fit.** The single-curve EUR
is the optimistic trap; the segmented EUR is the number you would defend in a
reserves review.

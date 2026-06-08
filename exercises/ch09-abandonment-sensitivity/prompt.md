## Exercise 9.4: Abandonment Rate Sensitivity
Using the hyperbolic fit from this chapter, calculate EUR for abandonment rates of 5, 10, 20, 50, and 100 bbl/d. Plot EUR vs. abandonment rate. Why does a lower abandonment rate significantly increase EUR, and what are the economic implications?

---

Well **OD-014** on **OML 58** has been history-matched to a hyperbolic Arps
decline: `qi_bopd = 1800`, `di_per_month = 0.15`, `b_factor = 0.6`. The EUR you
book against this well is *not* a single number. It depends on the
**abandonment rate** `q_abandon_bopd`, the production rate at which the well is
no longer worth keeping on. That rate is set by economics: oil price, lease
operating expense, and the cost of artificial lift all push the economic limit
up or down. Lower the abandonment rate (cheaper to keep producing, higher oil
price) and the well lives longer, sweeping more reserves into the EUR.

For a hyperbolic well the closed-form cumulative from `qi` down to `q_abandon`
is

```
EUR = (qi**b / (Di*(1-b))) * (qi**(1-b) - q_abandon**(1-b))
```

which is exactly `eur_hyperbolic(qi, Di, b, q_abandon)` (embedded for you).
Mind the units: `qi` is **bopd** (bbl/DAY) while `Di` and time are **per
month**, so `eur_hyperbolic` returns volume in **bopd·months**. Multiply by
`DAYS_PER_MONTH = 30.44` to report the booked EUR in **barrels** (this mirrors
the book's own day/month convention).

Write `eur_vs_abandonment(qi_bopd, di_per_month, b_factor, q_ab_list)`
returning a **dict** mapping each abandonment rate to its EUR in bbl:

| key                     | value                                                          |
|-------------------------|----------------------------------------------------------------|
| `q_abandon_bopd` (float)| `eur_bbl = eur_hyperbolic(qi, Di, b, q_ab) * DAYS_PER_MONTH`   |

Use the keys *exactly* as they appear in `q_ab_list` (one entry per rate, same
rates, no extras). Then call it on the OD-014 parameters over the
`Q_AB_LIST = [5, 10, 20, 50, 100]` (bopd) schedule already defined for you and
store the result in `eur_table`.

You should see EUR fall monotonically as the abandonment rate climbs; the
reserves you can book shrink as the economic limit rises. That single curve is
the economic-limit tradeoff: every dollar of added operating cost that lifts the
abandonment rate quietly strands barrels in the ground.

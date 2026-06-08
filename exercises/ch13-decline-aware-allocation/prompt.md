## Exercise 13.8: Decline-Aware Allocation
Production allocation should account for the fact that wells decline at different rates. Modify the allocation model so that each well's maximum rate decreases monthly according to its own Arps decline parameters. Re-optimize the allocation every month for a 12-month period and track how the optimal allocation shifts over time.

---

We'll work this on a 4-well OML block. The facility limits never change, but
**every well declines on its own clock**: each well's deliverability falls month
to month according to its own Arps exponential decline. So the allocation you
solved last month is already stale this month. You must **re-optimize every
month** for a full year and watch the optimal split drift.

The decline is plain Arps exponential, stated in the book exercise: a well's
maximum rate `month` periods from now is `qi * exp(-dm * month)`, with `month = 0`
being the initial rate. The single-month allocation is exactly the chapter's LP:
maximize total oil subject to three facility constraints (liquid `1/(1-wc)`, gas
`gor/1e6`, water `wc/(1-wc)`) with per-well bounds `0 <= rate <= qmax`.

The 4-well field and facility constants are embedded for you. The wells are:

| Well | qi (STB/d) | dm (1/mo) | GOR (scf/STB) | WC (frac) |
|------|-----------:|----------:|--------------:|----------:|
| 1    | 1500       | 0.02      | 500           | 0.10      |
| 2    | 1000       | 0.05      | 900           | 0.25      |
| 3    | 1200       | 0.01      | 400           | 0.40      |
| 4    |  800       | 0.08      | 1100          | 0.05      |

Facility limits: `MAX_LIQUID = 4000` bbl/d, `MAX_GAS = 2.5` MMscf/d,
`MAX_WATER = 600` bbl/d. Run `N_MONTHS = 12`.

Write three functions:

1. `qmax_at_month(qi, dm, month)`: Arps exponential, element-wise:
   returns `qi * np.exp(-dm * month)` (so `month = 0` returns the initial `qi`).

2. `optimize_month(qi, dm, gor, wc, month, max_liquid, max_gas, max_water)`:
   compute that month's per-well max with `qmax_at_month`, then run the chapter's
   LP (`scipy.optimize.linprog`, `method='highs'`) to **maximize total oil**
   under the three facility constraints, with bounds `0 <= rate <= qmax`.
   Return the tuple `(rates, total_oil)` where `rates` is the per-well array and
   `total_oil = float(rates.sum())`.

3. `schedule(qi, dm, gor, wc, n_months, max_liquid, max_gas, max_water)`:
   call `optimize_month` for `month = 0, 1, ..., n_months-1` and return a numpy
   array of length `n_months` holding each month's `total_oil`.

Then build the module-scope outputs the tests read:

```python
monthly_totals = schedule(QI, DM, GOR, WC, N_MONTHS, MAX_LIQUID, MAX_GAS, MAX_WATER)
total_month0  = float(monthly_totals[0])
total_month11 = float(monthly_totals[11])
```

> **Think about it:** the field's optimal oil declines every single month; the
> wells lose deliverability and the allocation can only divide a shrinking pie,
> never recover lost capacity. If you switched off decline (`dm = 0` for every
> well), what would the 12-month schedule look like, and why?

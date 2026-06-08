## Exercise 19.3: The Over-Booking Trap
Project 2's wells decline steeply enough that the terminal-decline cap never bites: confirm that removing it barely moves the field EUR. Then build the trap deliberately: take a long-life well (`qi = 1500`, `Di = 0.008`/month) and sweep the Arps exponent `b` from 0.3 toward 1.0, computing EUR with the cap (`modified_hyperbolic`) and without it (plain `hyperbolic`). Show how the *uncapped* EUR explodes as `b → 1` while the capped EUR stays bounded, and explain, in reserves-audit terms, why booking the uncapped number is indefensible: what does a `b` near 1 imply about a tail that is still flowing a century out?

---

The terminal-decline cap in Project 2 is not decoration; it is the single most
important reserves safeguard in the chapter. This exercise shows you *why*, by
removing it and watching what happens.

There are two parts. First, confirm the honest finding: Project 2's real wells
(`FITS`) decline steeply enough that removing the cap barely changes the field
EUR. Then build the trap on purpose: a long-life well (`TRAP_QI = 1500`,
`TRAP_DI = 0.008`/month) whose Arps exponent `b` you sweep toward 1.0, and watch
the *uncapped* EUR run away while the capped EUR stays bounded.

The data, decline machinery, `FITS`, and constants (`ECON`, `DAYS`, `DMIN`,
`HORIZON`, `TRAP_QI`, `TRAP_DI`, `B_LADDER`) are in the **do-not-edit** block.

Write **two functions** and **two module-level values**:

```python
def eur(qi, Di, b, cap=True):
    '''EUR in barrels: integrate the rate above the economic limit.
    cap=True -> modified_hyperbolic (terminal switch); cap=False -> raw hyperbolic.'''

def field_inflation(fits):
    '''Percent EUR inflation from removing the cap, for a set of wells {id:(qi,Di,b)}.'''
```

**Exact procedure:**

1. In `eur`, take `t = np.arange(0, HORIZON)`, build `q` with
   `modified_hyperbolic(t, qi, Di, b, DMIN)` when `cap` else `hyperbolic(t, qi, Di, b)`,
   keep `q = q[q >= ECON]`, and return `float(np.sum(q * DAYS))`.
2. `field_inflation(fits)` returns `(uncapped_total / capped_total - 1) * 100`, where
   each total sums `eur(*fits[w], cap=...)` over the wells. Then
   `field_inflation_pct = field_inflation(FITS)`, expect ≈ 0 for the steep real
   wells, but the function must work for *any* fits (a long-life high-b field is not safe).
3. `trap` = a dict `{b: {'capped': ..., 'uncapped': ..., 'inflation_pct': ...}}`
   for each `b` in `B_LADDER`, with `inflation_pct = (uncapped / capped - 1) * 100`.

Expose exactly these names: `eur`, `field_inflation`, `field_inflation_pct`, `trap`.

> **Think about it:** at `b = 0.99` the uncapped forecast books roughly **three
> times** the capped EUR: barrels the well would only "produce" by flowing above
> 20 bopd for centuries. A reserves auditor caps the decline for exactly this
> reason. What does a fitted `b` pinned at its upper bound tell you about whether
> the *hyperbolic model itself* is the right one for that well?

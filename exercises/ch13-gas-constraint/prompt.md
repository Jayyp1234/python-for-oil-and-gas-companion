## Exercise 13.2: Adding a Gas Constraint
Extend Exercise 13.1 with GORs of 600, 1,500, and 400 scf/STB and a gas handling limit of 2.5 MMscf/day. How does the optimal allocation change?

---

In Exercise 13.1 three OML wells fed a single pipeline capped at **2,500 STB/d**
and the answer was simply "fill the pipeline." Now the facility also has a
**gas-handling limit**, and that changes the character of the problem: a barrel
of oil from a gas-heavy well costs more *gas* capacity than a barrel from a
gas-lean well, so the optimizer must trade off oil against gas.

The three wells are: maximum oil rates `MAX_OIL = [1000, 800, 1500]` STB/d, with
gas-oil ratios `GOR = [600, 1500, 400]` scf/STB. There is no water cut here, so
liquid equals oil and the pipeline cap is `PIPELINE_BPD = 2500.0` STB/d. The
book's gas-handling limit is `GAS_MAX_MMSCFD = 2.5` MMscf/d.

Write a function that solves the allocation as a linear program for **any** gas
limit, so you can probe when the gas constraint actually bites:

```python
def allocate_with_gas(max_oil, gor, pipeline, gas_max):
    """Maximize total oil subject to:
         sum(rate)                    <= pipeline   (liquid, STB/d)
         sum(rate_i * gor_i) / 1e6    <= gas_max    (MMscf/d)
         0 <= rate_i <= max_oil_i
       Return (rates, total_oil) where total_oil = float(sum(rates))."""
```

Build it with `scipy.optimize.linprog`:

- Objective: maximize total oil = minimize `c = -np.ones(n)` (linprog minimizes).
- Inequality matrix `A_ub = np.array([np.ones(n), gor / 1e6])` with right-hand
  side `b_ub = [pipeline, gas_max]`: row 1 is the liquid cap, row 2 converts
  `rate * GOR` (scf/d) to MMscf/d and caps it at `gas_max`.
- `bounds = [(0, m) for m in max_oil]`.
- `method="highs"`. Read the rates from `result.x`; `total_oil = float(sum(rates))`.

Then produce these module-scope variables the tests will read:

```python
rates_book, total_oil_book   = allocate_with_gas(MAX_OIL, GOR, PIPELINE_BPD, GAS_MAX_MMSCFD)
rates_tight, total_oil_tight = allocate_with_gas(MAX_OIL, GOR, PIPELINE_BPD, 0.8)
```

> **Think about it:** at `gas_max = 2.5` the optimal pipeline-filling allocation
> only burns about `1.92` MMscf/d of gas, so the gas limit is **slack** and the
> answer is still `2500` STB/d, exactly Exercise 13.1. Drop the gas cap to
> `0.8` MMscf/d and the constraint **binds**: the optimizer keeps the gas-lean
> well (GOR 400) wide open and chokes back the rest, landing below the pipeline
> limit. Which well does linear programming fill *first* when gas, not liquid, is
> the bottleneck, and why?

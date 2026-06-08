# Hints

## Hint 1

This is a constrained maximization. `scipy.optimize.minimize` only *minimizes*,
so build an objective that returns the **negative** total oil and minimize that.
The total oil at an allocation `g` is just the sum of the embedded curve over the
six wells:

```python
def neg_total_oil(g):
    return -np.sum(gas_lift_response(q_base, g, a, b))
```

Note `gas_lift_response` is fully vectorized: pass the whole `g` array at once.

## Hint 2

Set up SLSQP with the budget as an inequality constraint and per-well bounds:

```python
n = len(q_base)
constraints = [{"type": "ineq", "fun": lambda x: total_gas - np.sum(x)}]  # >= 0
bounds = [(0.0, well_cap) for _ in range(n)]
x0 = np.full(n, total_gas / n)        # equal-split starting guess
res = minimize(neg_total_oil, x0, method="SLSQP",
               bounds=bounds, constraints=constraints)
gas_alloc = res.x
```

The `"ineq"` convention is `fun(x) >= 0`, so `total_gas - sum(x) >= 0` keeps you
inside the compressor budget.

## Hint 3

Compute the two oil totals and the percentage improvement, then return them in
order:

```python
total_opt_oil   = float(np.sum(gas_lift_response(q_base, gas_alloc, a, b)))
equal           = np.full(n, total_gas / n)
total_equal_oil = float(np.sum(gas_lift_response(q_base, equal, a, b)))
pct_improvement = (total_opt_oil - total_equal_oil) / total_equal_oil * 100.0
return gas_alloc, total_opt_oil, total_equal_oil, pct_improvement
```

Sanity check: for the six-well field with a 3500 Mscf/d budget you should get
`total_opt_oil ≈ 4895` STB/d, `total_equal_oil ≈ 4865` STB/d, and a modest
`pct_improvement ≈ 0.62%`. The optimizer pours more gas into the wells with the
steepest response (high `a`, low `b`) until every uncapped well's marginal gain
`a*b/(b+g)**2` matches; that common value is the shadow price of lift gas.

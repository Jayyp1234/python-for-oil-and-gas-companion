# Hints

## Hint 1

There is one solver and two objectives. Write `field_allocate` once as an
*objective-agnostic* linear program, then call it twice from `field_report`.
The constraints never change; only the coefficients you are maximizing. Inside
`field_allocate`, build the verified Chapter-13 constraint matrix exactly:

```python
A_ub = np.array([1.0/(1.0 - wc), gor/1e6, wc/(1.0 - wc)])  # liquid, gas, water
b_ub = np.array([max_liquid, max_gas, max_water])
```

`linprog` *minimizes*, so to maximize your objective pass `c = -objective_coeffs`.
The per-well limits go in `bounds = [(0, m) for m in max_oil]`, and you solve
with `method='highs'`.

## Hint 2

After `res = linprog(...)`, the optimal oil rates are `res.x`. Return three
things, in order:

```python
rates = res.x
achieved  = float(np.dot(objective_coeffs, rates))  # the objective value
total_oil = float(np.sum(rates))                    # always the oil sum
return rates, achieved, total_oil
```

Note `achieved` uses the *objective* coefficients (for max-oil that equals
`total_oil`; for max-profit it's dollars/day), while `total_oil` is *always*
just `sum(rates)`.

## Hint 3

`field_report` runs `field_allocate` twice:

```python
n = len(max_oil)
oil_rates, _, total_oil      = field_allocate(np.ones(n), ...)
profit_rates, total_profit, _ = field_allocate(price - op_cost, ...)
naive_oil = float(np.sum(max_oil))
```

Then recompute the facility usage *from the max-oil allocation* so you can see
which facility binds:

```python
gas_used    = float(np.sum(oil_rates * gor / 1e6))
water_used  = float(np.sum(oil_rates * wc / (1 - wc)))   # this one hits 700
liquid_used = float(np.sum(oil_rates / (1 - wc)))
```

Sanity check: `total_oil` should be about `4613` STB/d (water disposal binds at
700), `naive_oil` is `7800`, and `total_profit` is about `$279,157/d`. If
`total_oil` comes back as `7800`, your constraints aren't wired into the LP.

# Hints

## Hint 1

Both functions build the *same* linear program; only the objective vector `c`
changes. Remember `scipy.optimize.linprog` **minimizes**, so to *maximize*
something you negate it. For max-oil the objective is "total barrels", so
`c = -np.ones(n)`. The shared constraints are one pipeline cap plus per-well box
bounds:
```python
A_ub = [[1.0] * n]                  # one row: sum(rates) ...
b_ub = [pipeline]                   # ... <= pipeline
bounds = [(0, m) for m in max_oil]  # 0 <= rate_i <= max_oil_i
```

## Hint 2

Call the solver and read `result.x` (the per-well rates):
```python
result = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')
return result.x, float(result.x.sum())     # (rates, total_oil)
```
For `allocate_max_profit`, the only changes are the objective: compute the
per-barrel `margin = price - op_cost`, set `c = -margin`, keep the *same*
`A_ub`, `b_ub`, and `bounds`, then report
`total_profit = float(np.sum(margin * result.x))`.

## Hint 3

Finally assign the module-level outputs the tests read, in this exact order:
```python
rates_oil, total_oil = allocate_max_oil(MAX_OIL, PIPELINE_BPD)
rates_profit, total_profit = allocate_max_profit(MAX_OIL, OP_COST, OIL_PRICE, PIPELINE_BPD)
```
Sanity check: `total_oil` should be `2500.0` (the pipeline is full), and
`total_profit` should be `165500.0`. The profit run drops well 2 (the `$14`
well, lowest margin) to zero while wells 1 and 3 run flat out. If your profit
rates put barrels into well 2, you negated the wrong objective.

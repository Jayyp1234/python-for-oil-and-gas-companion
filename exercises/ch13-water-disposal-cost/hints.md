# Hints

## Hint 1

Start with the per-STB economics. For each well, the net revenue earned per STB
of oil is the price minus the operating cost minus the water-disposal surcharge:

```python
def net_revenue_per_stb(price, op_cost, wc, disposal):
    return price - op_cost - disposal * (wc / (1.0 - wc))
```

The key is `wc / (1 - wc)`: at a water cut of `wc`, every STB of oil drags up
`wc/(1-wc)` barrels of water with it, and you pay `disposal` dollars per barrel
to get rid of that water. NumPy broadcasts this across all five wells at once.

## Hint 2

The optimiser is the chapter's LP with a *different objective*. Instead of
maximising oil (`c = -np.ones(n)`), you maximise net revenue, so the objective
coefficients are the per-well net revenue. The constraint matrix `A_ub` and the
right-hand side `b_ub` are exactly the same as in the chapter:

```python
net = net_revenue_per_stb(price, op_cost, wc, disposal)
c = -net                                              # linprog minimises
A_ub = np.array([1.0/(1.0 - wc), gor/1e6, wc/(1.0 - wc)])
b_ub = np.array([max_liquid, max_gas, max_water])
bounds = [(0, m) for m in max_oil]
res = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')
```

Because you negated `c`, the optimised net revenue is `-res.fun` (a positive
dollar number), not `res.fun`.

## Hint 3

Return the three pieces in order and build the module-scope outputs:

```python
return res.x, -res.fun, float(np.sum(res.x))   # (rates, total_net, total_oil)

net_per = net_revenue_per_stb(OIL_PRICE, OP_COST, WC, WATER_DISPOSAL)
rates_net, total_net, total_oil = optimize_net_revenue(
    MAX_OIL, GOR, WC, OP_COST, OIL_PRICE, WATER_DISPOSAL,
    MAX_LIQUID, MAX_GAS, MAX_WATER)
```

Sanity check: `net_per` should be roughly `[62.6, 56.9, 65.0, 59.7, 63.9]`
$/STB, `total_oil` lands near `2558` STB/d, and `total_net` near `$153,342`/day.
Water disposal and gas handling both bind at their limits; liquid does not.

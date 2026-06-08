# Hints

## Hint 1

`cost` is just two counts turned into dollars. Build the boolean mask of flagged
feet, then count the two error types:
```python
flagged = gas_proba >= threshold
missed_gas   = int(np.sum(is_gas & ~flagged))   # true gas you failed to flag
false_alarms = int(np.sum(flagged & ~is_gas))   # flagged but not actually gas
return float(COST_MISS * missed_gas + COST_FALSE_ALARM * false_alarms)
```
Note the asymmetry: a miss is charged `COST_MISS` ($2M), a false alarm only
`COST_FALSE_ALARM` ($50k).

## Hint 2

`best_threshold` is a brute-force sweep. Evaluate `cost` at every grid point,
then take the cheapest:
```python
if grid is None:
    grid = np.round(np.arange(0.02, 0.601, 0.01), 2)
costs = np.array([cost(t, gas_proba, is_gas) for t in grid])
i = int(np.argmin(costs))          # np.argmin returns the FIRST minimum (lowest t on ties)
return float(grid[i]), float(costs[i])
```
Return the tuple `(best_t, best_cost)` in that order.

## Hint 3

Then compute the module-scope outputs the tests read:
```python
gas_proba = forest.predict_proba(X_test)[:, 2]
is_gas = (y_test == GAS)
best_t, best_cost = best_threshold(gas_proba, is_gas)
cost_at_half = cost(0.5, gas_proba, is_gas)
```
Sanity check: `cost_at_half` should be tens of millions (about `$22M`) because
the forest catches only ~half the gas at 0.5. `best_t` should land far below 0.5
(around `0.06`) and `best_cost` should drop to a few million; the asymmetric
costs reward catching gas even at the price of more false alarms. If your
`best_t` comes back at or above 0.5, re-check the direction of the `>=`
comparison and that misses are charged at `COST_MISS`, not `COST_FALSE_ALARM`.

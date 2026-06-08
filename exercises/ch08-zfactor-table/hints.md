# Hints

## Hint 1

`z_table` is a double loop: for every `P` in `pressures` and every `T` in
`temps_f`, call the provided `z_factor(GAMMA_G, P, T)` and store it. Key the dict
with `(int(P), int(T))` so the grader's integer lookups (e.g. `z_grid[(2000, 200)]`)
land exactly. You never touch the DAK math yourself; `z_factor` already wraps
`pseudocritical_properties` and `z_factor_DAK` for you.

## Hint 2

For `max_deviation`, you want the entry whose Z is farthest from 1 in *either*
direction, so compare `abs(Z - 1.0)`, not `Z` itself. The high-pressure values
climb above 1, the mid-pressure values dip below it; using the raw minimum would
pick the wrong corner if an overshoot were ever larger. `max(table.items(),
key=lambda kv: abs(kv[1] - 1.0))` gives you the `((P, T), Z)` winner; unpack and
return it as a flat `(P, T, Z)` tuple.

## Hint 3

Wire it up: `z_grid = z_table(PRESSURES, TEMPS_F)` then
`worst = max_deviation(z_grid)`. On this 0.65-gravity gas the deepest deviation is
the mid-pressure dip on the coldest row; the worst corner comes out around
`(2500, 150, 0.852)`. That is why `worst[1]` is `150`: colder gas is the most
non-ideal, and 2500 psia is near the bottom of the Z dip.

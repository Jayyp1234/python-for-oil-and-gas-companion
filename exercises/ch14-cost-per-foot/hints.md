# Hints

## Hint 1

The ROP declines with footage, so drilling gets slower as the run goes on. The
**time** to drill `F` ft is the integral of `1/ROP(f)` from 0 to `F`. With
`ROP(f) = rop0 * exp(-decline*f)`, that integral has a clean closed form: no
numerical integration needed:

```python
drill_hours = (np.exp(decline * F) - 1.0) / (rop0 * decline)
```

## Hint 2

Cost per foot adds the one-off bit cost and the spread rate charged over both
the trip and the drilling time, then divides by the footage:

```python
def cost_per_foot(F, bit_cost, trip_hours, spread_rate, rop0, decline):
    drill_hours = (np.exp(decline * F) - 1.0) / (rop0 * decline)
    total_hours = trip_hours + drill_hours
    return float((bit_cost + spread_rate * total_hours) / F)
```

Note the trade-off baked into the formula: as `F -> 0` the `bit_cost/F` term
blows up (trip too early), and as `F` grows the `exp(decline*F)/F` term blows up
(worn bit, slow drilling). The minimum sits in between.

## Hint 3

To find the optimum, just evaluate `cost_per_foot` on the grid and take the
`argmin`:

```python
def optimal_footage(bit_cost, trip_hours, spread_rate, rop0, decline,
                    f_grid=np.arange(500, 8000, 10.0)):
    cpfs = np.array([
        cost_per_foot(F, bit_cost, trip_hours, spread_rate, rop0, decline)
        for F in f_grid
    ])
    i = int(np.argmin(cpfs))
    return float(f_grid[i]), float(cpfs[i])
```

Sanity check with the OML-58 constants: `f_opt` should land near `2300` ft and
`cpf_min` near `$326`/ft. If your "optimum" sits at a grid endpoint (500 or
~7990), your CPF formula is monotone. Re-check the exponential drilling-time
term.

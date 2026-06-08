# Hints

## Hint 1

A time-depth comparison only works when every well is read at the *same* depths.
That's what `interp_days` is for: it's a one-liner around `np.interp`:

```python
def interp_days(depths, days, query_depths=DEPTH_GRID):
    return np.interp(query_depths, depths, days)
```

`np.interp(x, xp, fp)` returns the `fp` values (here, days) at the query points
`x` (here, depths), linearly interpolating between the well's known nodes.

## Hint 2

The **composite best** is the *fastest* time any well achieved at each depth.
Interpolate every well onto the grid, stack the curves, and take the element-wise
minimum:

```python
def composite_best(wells, query_depths=DEPTH_GRID):
    curves = [interp_days(d, t, query_depths) for (d, t) in wells]
    return np.minimum.reduce(curves)
```

`np.minimum.reduce([a, b, c])` returns the per-element minimum across all arrays;
exactly the lower envelope you want. The result is the same length as
`query_depths`.

## Hint 3

Savings is just the gap at TD between the current well and the composite:

```python
def time_savings(current, wells, query_depths=DEPTH_GRID):
    cur_d, cur_t = current
    current_total = float(interp_days(cur_d, cur_t, query_depths)[-1])
    composite_total = float(composite_best(wells, query_depths)[-1])
    return current_total - composite_total
```

Then build the four-well list and read off the outputs:

```python
composite_curve = composite_best(WELLS)
current_total = float(interp_days(CURRENT_DEPTHS, CURRENT_DAYS)[-1])
composite_total = float(composite_curve[-1])
savings_days = time_savings((CURRENT_DEPTHS, CURRENT_DAYS), WELLS)
```

Sanity check: `current_total` is `24.0` (the stuck-pipe well), `composite_total`
is `18.5` (the fastest offset at TD), so `savings_days` is `5.5`.

# Hints

## Hint 1

A bit run is just a depth window. Slice the log to the rows inside it with a
boolean mask, using a **half-open** interval `[depth_lo, depth_hi)` so adjacent
runs never double-count the boundary row:

```python
sub = df[(df.Depth >= depth_lo) & (df.Depth < depth_hi)]
```

Everything else (`footage`, `hours`, `avg_rop`, `avg_mse`, `cost_per_foot`) is
computed from `sub`.

## Hint 2

Each field maps to one line:

```python
footage = sub.Depth.max() - sub.Depth.min()      # ft drilled in the window
hours   = len(sub) * interval_hr                  # n samples * 2-min interval
avg_rop = sub.ROP.mean()                          # ft/hr
avg_mse = compute_mse(sub.Torque, sub.RPM, sub.WOB * 1000, sub.ROP, db).mean()
cost_per_foot = (bit_cost + spread_rate * hours) / footage
```

Two gotchas: `compute_mse` wants WOB in **lbf**, so pass `sub.WOB * 1000` (the
column is klbf); and wrap each field in `float(...)` so the dict holds plain
Python floats, not numpy/pandas scalars.

## Hint 3

`best_bit` just compares the three runs and returns the cheapest one's index:

```python
cpfs = [analyze_bit_run(df, lo, hi, cost, db, interval_hr, spread_rate)["cost_per_foot"]
        for (lo, hi), cost in zip(runs, costs)]
return int(np.argmin(cpfs))
```

Then build the outputs and sanity-check. Bit 1 (soft top) should win on $/ft:
its ROP is ~113 ft/hr so the rig spends little rig time per foot, while Bit 3
(hard base) crawls at ~27 ft/hr and burns expensive rig hours despite drilling
the least footage. Cost per foot is dominated by `spread_rate / ROP`, not the
bit invoice.

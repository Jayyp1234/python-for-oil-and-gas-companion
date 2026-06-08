# Hints

## Hint 1

`build_dashboard` is pure bookkeeping over `df`: no plotting, no new physics.
Pull the five columns you need (`Depth (ft)`, `ROP (ft/hr)`, `WOB (klbf)`,
`RPM`, `Torque (ft-lbs)`) and `n = len(df)`. The three easy fields are
definitions:

```python
total_footage = float(depth.max() - depth.min())
total_hours   = float(n * interval_hr)
avg_rop       = float(rop.mean())
```

## Hint 2

For MSE, reuse the embedded `compute_mse`, but remember it wants **WOB in
lbf**, so pass `wob * 1000.0` (the column is in klbf). Then efficiency is the
clipped CCS/MSE ratio, averaged:

```python
mse = compute_mse(torque, rpm, wob * 1000.0, rop, db)
avg_mse = float(np.mean(mse))
efficiency = np.clip(ccs_estimate(depth) / mse * 100.0, 0, 100)
avg_efficiency_pct = float(np.mean(efficiency))
```

`stick_slip_pct` is `100.0 * detect_stick_slip(torque, rpm).mean()` (the boolean
mask's mean is the fraction of flagged samples).

## Hint 3

Cost is just the rig spread rate times hours on bottom:

```python
total_cost_usd = float(spread_rate * total_hours)
```

Return a dict with **exactly** these 7 keys (no more, no fewer):
`total_footage`, `total_hours`, `avg_rop`, `avg_mse`, `avg_efficiency_pct`,
`stick_slip_pct`, `total_cost_usd`. Then call it on the seed-42 `drilling_data`,
store the result in `dashboard`, and pull out `total_footage`, `avg_rop`,
`avg_mse`, `stick_slip_pct`, `total_cost_usd` as top-level floats. Sanity check:
`avg_rop ~ 55.19`, `total_hours ~ 166.67`, and `total_cost_usd ~ $1.94M`.

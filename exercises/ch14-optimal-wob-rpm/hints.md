# Hints

## Hint 1

This is a data-mining problem, not a formula. You already have the `interval`
DataFrame with `WOB`, `RPM`, and `ROP` columns. The first step is to *bin* the
two continuous controls onto the fixed edges:
```python
d = interval.copy()
d["WOB_bin"] = pd.cut(d["WOB"], bins=WOB_BINS)   # edges 10,15,...,45
d["RPM_bin"] = pd.cut(d["RPM"], bins=RPM_BINS)   # edges 60,80,...,180
```
Each row now carries the `(WOB bin, RPM bin)` cell it falls into.

## Hint 2

Group by both bins, average the ROP in each cell, and reshape so WOB bins are
rows and RPM bins are columns:
```python
grid = (d.groupby(["WOB_bin", "RPM_bin"], observed=False)["ROP"]
          .mean()
          .unstack())
```
`grid` is a 7-row x 6-column table of mean ROP. That is exactly what `rop_grid`
should return.

## Hint 3

To find the optimum, flatten the table back to a Series indexed by
`(WOB bin, RPM bin)` and take its argmax:
```python
stacked = grid.stack()
best_wob, best_rpm = stacked.idxmax()   # the two pandas Interval objects
best_rop = float(stacked.max())         # the winning cell's mean ROP
return best_wob, best_rpm, best_rop
```
For this interval you should get WOB `(40, 45]`, RPM `(160, 180]`, and a mean
ROP near `80.6` ft/hr. Never hardcode that corner -- a different formation will
move the sweet spot, and the hidden tests check exactly that.

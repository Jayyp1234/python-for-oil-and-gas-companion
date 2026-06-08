# Hints

## Hint 1

Always start with `out = raw.copy()`; your function must not mutate the
input. The hidden tests check that the bad values are still present in
`raw` after you return.

## Hint 2

Mark physically impossible values as NaN with boolean masking:
`out.loc[out["oil_bopd"] < 0, "oil_bopd"] = np.nan` and
`out.loc[out["oil_bopd"] > 8000, "oil_bopd"] = np.nan`. Only the cells
flagged by the mask are changed.

## Hint 3

Sort *before* interpolating. `out.sort_values(["well", "date"])` puts
each well's records in time order so `interpolate` knows which cell is
the "previous" valid value.

## Hint 4

Per-well interpolation uses `groupby` + `transform`:
```python
out["oil_bopd"] = out.groupby("well")["oil_bopd"].transform(
    lambda s: s.interpolate(method="linear", limit=2)
)
```
`transform` keeps the original index/length so you can assign the
result back into the same column.

## Hint 5

Derived columns are one-line expressions:
- `out["total_liquid_bpd"] = out["oil_bopd"] + out["water_bwpd"]`
- `out["water_cut_pct"] = (out["water_bwpd"] / out["total_liquid_bpd"] * 100).round(1)`

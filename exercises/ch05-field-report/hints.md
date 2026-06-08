# Hints

## Hint 1

`fig, axes = plt.subplots(2, 2, figsize=(14, 9))` gives a 2-D array of
panels. Index them as `axes[0,0]`, `axes[0,1]`, `axes[1,0]`, `axes[1,1]`.

## Hint 2

For panel 1, sum across wells per month with
`hist.groupby("month")["oil_bopd"].sum()`. That returns a Series indexed
by month, ready to plot.

## Hint 3

For panel 2, `top5 = snapshot.sort_values("oil_bopd",
ascending=False).head(5)`, then `axes[0, 1].barh(top5["well"],
top5["oil_bopd"])` and `axes[0, 1].invert_yaxis()`.

## Hint 4

Panel 4's bubble map: capture the scatter return so you can colorbar it.

```python
sc = axes[1, 1].scatter(
    snapshot["lon"], snapshot["lat"],
    s=snapshot["oil_bopd"] / 4, c=snapshot["water_cut"],
    cmap="RdYlGn_r",
)
fig.colorbar(sc, ax=axes[1, 1], label="Water cut")
```

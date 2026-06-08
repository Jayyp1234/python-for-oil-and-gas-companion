# Hints

## Hint 1

For `latest_summary`, find `last = df["month"].max()` and `prev = last -
1`. Loop wells with `df.groupby("well")`, pull each well's `last` and `prev`
rows, and build a dict per well. Collect them into a `pd.DataFrame`.

## Hint 2

`mom_oil_change` is just `cur["oil_bopd"] - was["oil_bopd"]`. `water_cut`
and `gor` come from the current row. Wrap the integer fields in `int(...)`
so the summary holds clean values.

## Hint 3

`field_total` is `int(summary[col].sum())` for each of the three rate
columns. For the figure, `fig, axes = plt.subplots(2, 3, ...)`; stack the
oil contribution with repeated `ax.bar([...], [...], bottom=running_total)`
calls, and use `ax.scatter` for the oil-vs-water-cut panel.

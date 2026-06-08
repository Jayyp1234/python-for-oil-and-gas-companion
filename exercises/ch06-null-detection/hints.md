# Hints

## Hint 1

`lasio.read(io.StringIO(las_text)).df()` gives you a DataFrame where the
`-999.25` nulls are already `NaN`. Count them per column with
`df[col].isna().sum()`.

## Hint 2

Build one row per column (`{"curve": col, "n_null": n, "null_pct":
100*n/len(df)}`. Collect into a `pd.DataFrame`, then
`.sort_values("null_pct", ascending=False)`.

## Hint 3

`unreliable_curves` filters that summary: `summary[summary["null_pct"] >
threshold]["curve"]` as a list. Use `>` (strictly greater), so a curve
exactly at the threshold is not flagged.

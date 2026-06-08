# Hints

## Hint 1

Outliers are judged **per well**: a rate that's huge for OD-002 might be
normal for OD-003. Loop `df.groupby(well_col)` and compute each well's own
mean and std.

## Hint 2

The z-score is `(g[value_col] - mean) / std`. Flag rows where `z.abs() >
n_sigma`. Add that z back as a `z_score` column on the flagged subset.

## Hint 3

Collect each well's flagged rows and `pd.concat` them. If nothing is
flagged, return an empty DataFrame that still has the expected columns
(`list(df.columns) + ["z_score"]`) so downstream code doesn't break.

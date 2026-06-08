# Hints

## Hint 1

Build the masks once, then reuse them. `missing_mask = df["oil_bopd"].isna()
| df["water_bwpd"].isna()`; `impossible_mask = (df["oil_bopd"] < 0) |
(df["water_bwpd"] < 0)`; `duplicate_mask = df.duplicated(["well_id","date"],
keep="first")`.

## Hint 2

Gaps and outliers are per-well loops. For gaps, compare each well's actual
dates against `pd.date_range(min, max, freq="MS")`. For outliers, take each
well's oil, compute mean/std, and count rows beyond `3 * std`.

## Hint 3

Readiness counts only *hard* faults: `hard = missing_mask | impossible_mask
| duplicate_mask`, then `100 * (1 - hard.sum() / len(df))`. Outliers and gaps
are reported but deliberately don't lower the score: a real workover spike
shouldn't fail an otherwise-good record.

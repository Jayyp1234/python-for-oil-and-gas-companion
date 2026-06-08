# Hints

## Hint 1

`df.duplicated(subset=["well_id", "date"], keep="first")` marks the repeat
rows; `.sum()` counts them and `df[~mask]` drops them. Capture the count
before you drop.

## Hint 2

For negatives, loop the rate columns: `neg = df[col] < 0`, add `neg.sum()`
to the tally, then `df.loc[neg, col] = np.nan`. Do this *before* the derived
columns so the bad value never leaks into water_cut or cum_oil.

## Hint 3

A per-well cumulative is a grouped cumsum. Compute the per-row volume first
(`oil_bopd * days_on`), then `.groupby(df["well_id"]).cumsum()`. Count
`n_missing` from the cleaned frame: `df[["oil_bopd","water_bwpd"]].isna()
.sum().sum()`.

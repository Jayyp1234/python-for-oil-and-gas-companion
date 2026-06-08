A single month that's wildly off the trend is either a **real event** (a
workover that doubled rate, a well test) or a **data error** (a fat-fingered
entry). Either way you want it flagged for a human to look at, never
silently averaged in.

The starter builds two years of monthly oil for two wells. **OD-001** has one
planted spike; **OD-002** is clean. Write
`flag_outliers(df, well_col, value_col, n_sigma=3.0)`:

1. For each well, compute the mean and standard deviation of `value_col`.
2. Compute each row's z-score `(value − mean) / std`.
3. Return the rows whose **|z| > n_sigma**, with a `z_score` column added.

A well with no outliers contributes nothing. (This is the classic z-score
screen; on small samples it's blind, which is why you run it across a full
history, and why a flag means "go look", not "delete".)

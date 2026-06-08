# Hints

## Hint 1

The severity index is just the **coefficient of variation** of torque inside a
rolling window: the same quantity the chapter's `detect_stick_slip` thresholds,
but kept as a number instead of a boolean. Build it with pandas rolling:
```python
tq = pd.Series(torque)
cv = tq.rolling(window).std() / tq.rolling(window).mean()
```
`rolling().std()` uses `ddof=1` by default; leave it. Guard the divide by
replacing a zero mean with `NaN`: `.mean().replace(0, np.nan)`.

## Hint 2

A severity *index* reads 0 to 1, so clip the CV: `cv.clip(0, 1)`. Return the
full Series; the first `window-1` rows will be `NaN` because the window has not
filled yet, and that is expected. Do **not** drop those rows; the tests check
that `len(severity) == len(well)`.

## Hint 3

For `rop_reduction`, recompute the severity from `df["Torque"]`, split the rows,
and average the ROP in each bucket:
```python
sev = stick_slip_severity(df["Torque"], window=window)
severe = sev > severity_threshold
mild = sev <= severity_threshold
rop_severe = df["ROP"][severe].mean()
rop_mild = df["ROP"][mild].mean()
reduction_pct = 100 * (1 - rop_severe / rop_mild)
```
Sanity check: `max_severity` lands around `0.49`, severe rows drill at ~24 ft/hr
versus ~40 ft/hr for the calm rock, and `reduction_pct` comes out near **40%**.
Because severity is std ÷ mean, doubling every torque reading must leave it
unchanged. If a scale-invariance check fails, you used raw std, not the CV.

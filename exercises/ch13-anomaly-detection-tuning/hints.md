# Hints

## Hint 1

Both functions share the same first three lines. Wrap the raw array in a
`pandas.Series`, then let pandas do the heavy lifting:
```python
s = pd.Series(series)
mean = s.rolling(window).mean()
std = s.rolling(window).std()
```
`.rolling(window)` returns `NaN` for the first `window - 1` points (the window
isn't full yet). That's fine: comparisons against `NaN` are always `False`, so
those warm-up points are never flagged.

## Hint 2

A point is anomalous when it leaves the mean ± σ·std band on either side:
```python
flags = (s < mean - sigma * std) | (s > mean + sigma * std)
return int(flags.sum())     # True counts as 1
```
For `tp_fp`, pull the integer positions of the flagged points and split them at
`true_start`:
```python
idx = np.where(flags.values)[0]
tp = int(np.sum(idx >= true_start))   # inside the injected fault
fp = int(np.sum(idx <  true_start))   # noise upstream of it
return tp, fp
```

## Hint 3

Then compute the three module-scope variables exactly as named:
```python
flags_14_2 = count_flags(SERIES, 14, 2.0)
flags_7_2  = count_flags(SERIES, 7, 2.0)
tp_14_2, fp_14_2 = tp_fp(SERIES, 14, 2.0, TRUE_ANOMALY_START)
```
Sanity-check the numbers: the 14/2.0 setting flags **15** points (7 real + 8
false), and the 7/2.0 setting flags **4**. If you widen σ the count must *drop*,
never rise. A wider band can only ever flag fewer points. If your counts come
out off-by-one, you're probably flagging the `NaN` warm-up region; let the
default `NaN`-is-False behaviour handle it instead of filling NaNs with 0.

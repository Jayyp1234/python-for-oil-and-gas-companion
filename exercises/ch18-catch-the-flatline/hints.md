# Hints

## Hint 1

The whole exercise is about *two kinds* of anomaly. The IsolationForest from the
chapter catches readings of the wrong **magnitude**: a spike, a washout, an
out-of-range value. A flatline is different: every point sits at a perfectly
normal value, so nothing looks wrong *individually*. What gives it away is that
the curve has **stopped moving**. To see "stopped moving," measure variation over
a short trailing window: a rolling standard deviation.

## Hint 2

For the contextual detector, lean on pandas. A trailing rolling std over `NPHI`
collapses to ~0 once the window sits fully inside the constant interval:

```python
depth, df, flat_mask = build_flatlined_well(seed)
rstd = df['NPHI'].rolling(window, min_periods=window).std()
flagged = (rstd < thresh).fillna(False).values
return float((flagged & flat_mask).sum() / flat_mask.sum())
```

The first `WINDOW - 1` flatlined samples still straddle the moving curve just
before the flatline, so they keep some variation. That is why recall lands near
`0.75` (12 of 16), not `1.0`.

## Hint 3

For the magnitude detector, reuse the chapter's QC recipe exactly: log-transform
`RT`, standardise, fit `IsolationForest(contamination=..., random_state=0)`, and
score recall on the **same** `flat_mask`:

```python
Xa = df.copy(); Xa['RT'] = np.log10(Xa['RT'])
Xa = StandardScaler().fit_transform(Xa.values)
iso = IsolationForest(contamination=contamination, random_state=ISO_RANDOM_STATE).fit(Xa)
flagged = iso.predict(Xa) == -1
return float((flagged & flat_mask).sum() / flat_mask.sum())
```

Expect this recall to be ~`0`; the flatline is invisible to a magnitude
detector. Finally, assign the two graded scalars (keep the function callable, so
the scalar uses a *distinct* name):

```python
flatline_recall_rollingstd = flatline_recall_rolling(3)
flatline_recall_iso = flatline_recall_isoforest(3)
```

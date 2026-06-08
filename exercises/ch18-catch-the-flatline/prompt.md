## Exercise 18.4: Catch the Flatline
The isolation forest missed the stuck-tool flatline because each point looked normal. Write a simple contextual detector: flag any depth where a log's rolling standard deviation over a short window drops near zero. Inject a flatlined neutron interval, show your detector catches it, and explain why this contextual check and the isolation forest are complementary rather than redundant.

---

The isolation forest in this chapter is a **magnitude** detector: it flags
readings of the wrong *size*. A stuck logging tool that **flatlines** a curve at
a perfectly normal value slips straight through, since every individual point looks
fine, and only the *lack of variation* betrays it. That is a **contextual**
anomaly, and it needs a different check: a short **rolling standard deviation**
that notices the curve has stopped moving.

You are given a verified well builder (embedded, do not edit). The helper
`build_flatlined_well(seed=3)` calls `make_well_with_bad_data(seed)`, then
overwrites the **NPHI** curve with its own value at index `FLAT_START` across a
short interval, so the flatline sits at a *normal* value and is the **only**
anomaly we score against. It returns `(depth, df, flat_mask)`, where `flat_mask`
is `True` over exactly the flatlined rows.

Embedded constants (do not change them):

- `FLAT_START = 120`: index where the flatline begins
- `FLAT_LEN = 16`: number of constant samples
- `WINDOW = 5`: rolling-window length
- `STD_THRESH = 0.004`: a rolling std below this counts as "stuck"
- `ISO_CONTAM = 0.08`: IsolationForest contamination
- `ISO_RANDOM_STATE = 0`: IsolationForest random_state

Write **two** small detector functions:

```python
def flatline_recall_rolling(seed=3, window=WINDOW, thresh=STD_THRESH):
    """Contextual detector. Flag depths where NPHI's *trailing* rolling standard
    deviation drops below `thresh` (the curve has stopped moving). Return recall
    against flat_mask."""
    depth, df, flat_mask = build_flatlined_well(seed)
    rstd = df['NPHI'].rolling(window, min_periods=window).std()
    flagged = (rstd < thresh).fillna(False).values
    return float((flagged & flat_mask).sum() / flat_mask.sum())


def flatline_recall_isoforest(seed=3, contamination=ISO_CONTAM):
    """Magnitude detector. Standardise the well and run IsolationForest, then
    return its recall on the SAME flat_mask."""
    depth, df, flat_mask = build_flatlined_well(seed)
    Xa = df.copy(); Xa['RT'] = np.log10(Xa['RT'])
    Xa = StandardScaler().fit_transform(Xa.values)
    iso = IsolationForest(contamination=contamination, random_state=ISO_RANDOM_STATE).fit(Xa)
    flagged = iso.predict(Xa) == -1
    return float((flagged & flat_mask).sum() / flat_mask.sum())
```

Then assign these **exact** module-level output names (note the scalar for the
forest is `flatline_recall_iso`, kept distinct from the function so the function
itself stays callable):

```python
flatline_recall_rollingstd = flatline_recall_rolling(3)
flatline_recall_iso = flatline_recall_isoforest(3)
```

> **Think about it:** at `seed=3` the rolling-std detector catches the stuck-tool
> flatline (recall ~`0.75`; the trailing window of size 5 means the first
> `WINDOW - 1` flatline samples still straddle pre-flatline points, so they keep
> moving), while IsolationForest misses it almost entirely (recall ~`0`). Every
> flatlined point sits at a perfectly normal magnitude, so the forest has nothing
> to isolate. The two detectors are **complementary, not redundant**: one catches
> the wrong *size*, the other catches the wrong *behaviour*. Why does no single
> detector catch every failure?

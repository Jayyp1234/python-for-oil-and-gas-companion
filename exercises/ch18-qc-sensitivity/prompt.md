## Exercise 18.3: Tuning the QC Sensitivity
Sweep the isolation forest's `contamination` from 0.02 to 0.15 on the well with injected faults, and plot recall and precision against it. At what setting do you catch every real fault, and what does that cost you in false alarms? If a flagged foot triggers a costly manual review, where would you set it, and how does that decision mirror the classification threshold of Chapter 17?

---

The isolation forest's `contamination` is the one judgement call in automated log
QC: it is your *estimate of how dirty the data is*, and it sets how aggressively
the forest flags. Turn it up and you catch every real fault, but you also start
flagging good feet, and every false alarm is a wasted manual review. Turn it down
and the false alarms vanish, but real bad readings slip through into your
petrophysical calculations. This is the exact recall/precision trade-off you
tuned with the classification threshold in Chapter 17, wearing different clothes.

The verified `make_well_with_bad_data` generator is embedded for you under a
**"do not edit"** banner; it builds a clean depth-ordered log run with realistic
tool/sensor failures injected at *known* depths, so you have ground truth to score
against. **Do not modify it.**

Your task: sweep `contamination` over a grid and, for each setting, measure how
much of the known damage you catch (**recall**) and how clean your flags are
(**precision**), then find the gentlest setting that still catches essentially
everything.

Write **one** function:

```python
def qc_sensitivity(seed=3, contaminations=(0.02, 0.05, 0.08, 0.11, 0.15), target_recall=0.9):
    ...
    return recalls, precisions, smallest_safe
```

**Exact procedure** (match it so the anchors reproduce):

1. `depth, well, bad = make_well_with_bad_data(seed=seed)`.
2. Standardise on **this well only**: "normal" is well-specific, so fit the
   scaler on the well's own rows, clustering RT on `log10` as the chapter does:
   ```python
   Xa = well.copy(); Xa["RT"] = np.log10(Xa["RT"])
   Xa = StandardScaler().fit_transform(Xa.values)
   ```
3. For each `c` in `contaminations`:
   ```python
   iso = IsolationForest(contamination=c, random_state=0).fit(Xa)
   flagged = iso.predict(Xa) == -1
   recall    = (flagged & bad).sum() / bad.sum()
   precision = (flagged & bad).sum() / max(flagged.sum(), 1)
   ```
   Append each as a **plain float**, in the **same order** as `contaminations`.
4. `smallest_safe` = the **smallest** contamination whose recall `>= target_recall`,
   or `None` if no setting reaches it.
5. `return (recalls, precisions, smallest_safe)`: `recalls` and `precisions` are
   lists of floats aligned with `contaminations`.

**Embedded constants** (use exactly these): `CONTAMS = (0.02, 0.05, 0.08, 0.11, 0.15)`;
every `IsolationForest` uses `random_state=0`; `TARGET_RECALL = 0.9`.

Then call it once at module level and unpack into these **exact** output names:

```python
recalls, precisions, smallest_safe_contamination = qc_sensitivity(3)
```

> **Think about it:** at the gentle end (`c=0.02`) precision is perfect but recall
> is dismal: you flag almost nothing, so you miss most of the damage. Crank
> `contamination` up and recall climbs to 1.0 (you catch every injected fault),
> but precision falls as good feet get caught in the net. The gentlest setting
> that still catches everything is the sweet spot, and if a flagged foot triggers
> a costly review, you might deliberately accept a little less recall to protect
> precision. Where would *you* set it, and why is that the same decision you made
> at the classification threshold in Chapter 17?

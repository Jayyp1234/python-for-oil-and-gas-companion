# Hints

## Hint 1

Build the standardised matrix **once**, before the loop; it does not change with
contamination. Fit the scaler on this well's own rows, and put RT on its log
scale first (exactly as the chapter does):
```python
depth, well, bad = make_well_with_bad_data(seed=seed)
Xa = well.copy(); Xa["RT"] = np.log10(Xa["RT"])
Xa = StandardScaler().fit_transform(Xa.values)
```
`bad` is the ground-truth boolean mask of injected faults; keep it to score against.

## Hint 2

Loop over the contamination grid, fitting a fresh forest each time (always
`random_state=0` so the result is reproducible), and turn its flags into recall
and precision against `bad`:
```python
recalls, precisions = [], []
for c in contaminations:
    iso = IsolationForest(contamination=c, random_state=0).fit(Xa)
    flagged = iso.predict(Xa) == -1            # True where the forest cries foul
    caught = (flagged & bad).sum()             # flagged AND genuinely bad
    recalls.append(float(caught / bad.sum()))           # of the damage, how much did we catch?
    precisions.append(float(caught / max(flagged.sum(), 1)))  # of our flags, how many were real?
```
Append plain floats in the same order as `contaminations`. The `max(..., 1)`
guards against a zero-flag setting.

## Hint 3

The gentlest safe setting is just the first contamination whose recall clears the
target. `contaminations` is already sorted ascending, so scan left to right:
```python
smallest_safe = next((c for c, r in zip(contaminations, recalls)
                      if r >= target_recall), None)
return recalls, precisions, smallest_safe
```
Then call it once and unpack into the exact module names the tests read:
```python
recalls, precisions, smallest_safe_contamination = qc_sensitivity(3)
```
Sanity check: recall should only *rise* as contamination grows while precision
only *falls*: the same recall/precision trade-off you tuned at the Chapter 17
classification threshold.

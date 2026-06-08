# Hints

## Hint 1

`gas_recall` is just the recall of one class at a chosen probability cut. Pull the
gas-class column out of `predict_proba` and compare it to the threshold:
```python
proba = model.predict_proba(X_test)[:, GAS]   # GAS == 2
flagged = proba >= threshold
is_gas = (y_test == GAS)
return float((flagged & is_gas).sum() / is_gas.sum())
```
The denominator is *every* true gas foot; the numerator is the true gas feet you
flagged. `& ` (bitwise-and) on two boolean arrays gives "true gas AND flagged".

## Hint 2

`fit_forest` is a one-liner: the forest must be deterministic, so set
`random_state=0` and keep `n_estimators=200`:
```python
def fit_forest(X_train, y_train):
    return RandomForestClassifier(n_estimators=200, random_state=0).fit(X_train, y_train)
```
Then carve the fixed-seed quarter of the training rows with `SUBSET_SEED`:
```python
rng = np.random.default_rng(SUBSET_SEED)
idx = rng.choice(len(X_train), size=len(X_train) // 4, replace=False)
X_q, y_q = X_train[idx], y_train[idx]
```

## Hint 3

Fit both forests and assemble the five outputs with the EXACT names the tests read:
```python
forest_full    = fit_forest(X_train, y_train)
forest_quarter = fit_forest(X_q, y_q)

recall_full_default    = gas_recall(forest_full,    X_test, y_test, DEFAULT_THR)
recall_quarter_default = gas_recall(forest_quarter, X_test, y_test, DEFAULT_THR)
recall_full_low        = gas_recall(forest_full,    X_test, y_test, LOW_THR)
threshold_lift = recall_full_low - recall_full_default
data_lift      = recall_full_default - recall_quarter_default
```
Sanity check: `recall_full_default ~ 0.56`, `recall_full_low ~ 0.72`,
`recall_quarter_default ~ 0.44`. So `threshold_lift ~ 0.16` is larger than
`data_lift ~ 0.12`: the free knob beats 4x more data on this rare class.

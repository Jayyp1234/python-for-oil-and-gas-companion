## Exercise 17.3: Does More Data Beat a Better Threshold?
Cut the training set to 25% of its rows and refit the forest; then restore the full set. Report gas-sand recall at the default 0.5 threshold for both. Does four times the data help the rare class as much as moving the threshold did? What does your answer imply about where to spend effort when a pay facies is being missed: more wells, or better calibration?

---

The gas sand is only ~7% of the section, and at the default 0.5 probability cut a
random forest catches barely half of it. There are two levers you could pull to
find more gas: **gather more labelled training feet** (expensive, that means more
core and more interpretation) or **lower the decision threshold** so a foot needs
less model confidence before you flag it (free; it is one number). This exercise
makes you measure both on the same OML-58 test set and see which one moves the
rare-class recall further.

The verified `make_facies_dataset` generator and `FACIES`/`CENTROIDS` constants are
embedded for you. **Do not modify them or re-derive the rock physics.** The data
is already loaded and split exactly as in the chapter:

```python
rock = make_facies_dataset()
X = rock[['GR', 'RHOB', 'NPHI', 'RT']].values
y = rock['facies'].values
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=0, stratify=y)
```

The constants you need are also defined: `GAS = 2` (the gas-sand label),
`SUBSET_SEED = 42`, `DEFAULT_THR = 0.5`, and `LOW_THR = 0.2`.

Your tasks:

1. Write `gas_recall(model, X_test, y_test, threshold) -> float`. Take the model's
   probability for the gas class, `proba = model.predict_proba(X_test)[:, GAS]`,
   flag every test foot with `proba >= threshold`, and return the **recall of the
   gas class at that cut**: the fraction of true gas feet that were flagged:

   ```python
   flagged = proba >= threshold
   is_gas = (y_test == GAS)
   return float((flagged & is_gas).sum() / is_gas.sum())
   ```

2. Write `fit_forest(X_train, y_train) -> RandomForestClassifier` that returns a
   trained forest: `RandomForestClassifier(n_estimators=200, random_state=0).fit(X_train, y_train)`.

3. Carve out a fixed-seed **quarter** of the training rows:

   ```python
   rng = np.random.default_rng(SUBSET_SEED)
   idx = rng.choice(len(X_train), size=len(X_train) // 4, replace=False)
   X_q, y_q = X_train[idx], y_train[idx]
   ```

4. Fit both forests and assign these EXACT output variable names:

   ```python
   forest_full = fit_forest(X_train, y_train)
   forest_quarter = fit_forest(X_q, y_q)

   recall_full_default    = gas_recall(forest_full,    X_test, y_test, DEFAULT_THR)
   recall_quarter_default = gas_recall(forest_quarter, X_test, y_test, DEFAULT_THR)
   recall_full_low        = gas_recall(forest_full,    X_test, y_test, LOW_THR)
   threshold_lift = recall_full_low - recall_full_default   # gain from a lower bar
   data_lift      = recall_full_default - recall_quarter_default  # gain from 4x data
   ```

> **Think about it:** `threshold_lift` is what a free knob bought you; `data_lift`
> is what four times as much training data bought you. Which is bigger here? Lowering
> the bar from 0.5 to 0.2 lifts gas recall from ~0.56 to ~0.72, while shrinking the
> training set to a quarter only drops it to ~0.44, so on this rare class, **better
> calibration beats 4x more data**. Why does the threshold move recall in larger
> steps than the data does, and what does that buy you (and cost you) in false alarms?

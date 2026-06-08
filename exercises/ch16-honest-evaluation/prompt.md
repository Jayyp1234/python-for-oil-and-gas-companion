## Exercise 16.4: Honest vs. Dishonest Evaluation
Deliberately evaluate a model the *wrong* way: fit a random forest on the full dataset and score it on that same data. Compare the (inflated) score to a proper held-out test score and a cross-validated score. Quantify the gap. Then explain, in two or three sentences, why reporting the training score would mislead an asset team deciding whether to trust the model on un-cored wells.

---

The single most common way to fool yourself in machine learning is to **score a
model on the same data it trained on.** A `RandomForestRegressor` can nearly
memorize its training set, so the "same-data" R² looks spectacular, and means
nothing about how the model will do on the *next* well. This exercise puts three
evaluation protocols side by side on the OML-58 porosity problem so you can see,
in numbers, how big the lie is.

The verified `make_log_dataset` generator from the chapter is embedded for you:
**do not modify it.** It maps four wireline logs (`GR`, `RHOB`, `NPHI`, `RT`) to
core porosity (`PHI_core`).

Embedded constants (already defined for you): `FEATURE_COLS = ['GR','RHOB','NPHI','RT']`,
`N_ESTIMATORS = 150`, `TEST_SIZE = 0.25`, `SPLIT_SEED = 0`.

Write **`evaluate_three_ways(df, seed=0)`** that takes a logs DataFrame and
returns a dict with three R² scores, computed exactly as follows. Let
`X = df[FEATURE_COLS].values` and `y = df['PHI_core'].values`.

1. **`'dishonest'`**: the leak. Fit
   `RandomForestRegressor(n_estimators=N_ESTIMATORS, random_state=seed)` on the
   **full** `X, y`, then score with `r2_score(y, rf.predict(X))`. Predictions on
   the *same rows it trained on*.

2. **`'honest_test'`**: held-out test. Split once with
   `train_test_split(X, y, test_size=TEST_SIZE, random_state=seed)`, fit a
   **fresh** `RandomForestRegressor(n_estimators=N_ESTIMATORS, random_state=seed)`
   on the train split, then score `r2_score(y_test, rf.predict(X_test))`.

3. **`'cv'`**: 5-fold cross-validation. Return
   `cross_val_score(RandomForestRegressor(n_estimators=N_ESTIMATORS, random_state=seed),
   X, y, cv=KFold(5, shuffle=True, random_state=0), scoring='r2').mean()`.

Return `{'dishonest': ..., 'honest_test': ..., 'cv': ...}`.

Then call it once on the default dataset and unpack the three scores into the
**exact** variable names the tests read:

```python
evald = evaluate_three_ways(make_log_dataset())
dishonest_r2   = evald['dishonest']
honest_test_r2 = evald['honest_test']
cv_r2          = evald['cv']
```

> **Think about it:** the same-data score comes out around `0.99`, but the
> held-out test and the cross-validated score both land near `0.91`, and they
> *agree with each other* to a couple of thousandths. That agreement is the
> point: two independent honest protocols tell the same story, while the
> dishonest one inflates the number by a wide margin. Which of these three would
> you put in a report to the asset team, and why would the `0.99` get you in
> trouble on the next well?

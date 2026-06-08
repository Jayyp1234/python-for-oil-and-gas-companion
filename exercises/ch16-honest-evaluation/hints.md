# Hints

## Hint 1

Pull the features and target out of the DataFrame once at the top:
```python
X = df[FEATURE_COLS].values
y = df["PHI_core"].values
```
Then build each of the three scores from `X` and `y`. Every estimator takes
`n_estimators=N_ESTIMATORS` and `random_state=seed` so the numbers are
reproducible.

## Hint 2

The **dishonest** score is the whole lesson: fit on the full data and then
predict on that *same* data.
```python
rf_full = RandomForestRegressor(n_estimators=N_ESTIMATORS, random_state=seed)
rf_full.fit(X, y)
dishonest = r2_score(y, rf_full.predict(X))   # scored on the rows it trained on
```
This is exactly what you must NOT do in practice; the forest has nearly
memorized `y`, so R² jumps toward 0.99.

## Hint 3

The two honest protocols:
```python
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=TEST_SIZE, random_state=seed)
rf = RandomForestRegressor(n_estimators=N_ESTIMATORS, random_state=seed)
rf.fit(X_tr, y_tr)
honest_test = r2_score(y_te, rf.predict(X_te))

cv = cross_val_score(
    RandomForestRegressor(n_estimators=N_ESTIMATORS, random_state=seed),
    X, y, cv=KFold(5, shuffle=True, random_state=0), scoring="r2").mean()

return {"dishonest": dishonest, "honest_test": honest_test, "cv": cv}
```
Both honest numbers should land near 0.91 and agree with each other; the
dishonest one is the outlier. Finally call it once and unpack:
`evald = evaluate_three_ways(make_log_dataset())`.

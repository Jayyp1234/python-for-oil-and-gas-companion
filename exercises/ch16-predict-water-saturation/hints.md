# Hints

## Hint 1

Set up your features and target straight off the embedded constants. The four
logs are the inputs and `SW_core` is the label:
```python
X = df[FEATURE_COLS].values   # FEATURE_COLS = ['GR', 'RHOB', 'NPHI', 'RT']
y = df['SW_core'].values
```
Then make a single train/test split with the exact constants given:
```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=TEST_SIZE, random_state=seed)
```
`random_state=seed` is what makes your numbers reproducible.

## Hint 2

Fit the forest with `N_ESTIMATORS` trees and the same seed, predict on the
held-out test set, and score it:
```python
rf = RandomForestRegressor(n_estimators=N_ESTIMATORS, random_state=seed)
rf.fit(X_train, y_train)
pred = rf.predict(X_test)
test_r2 = r2_score(y_test, pred)
rmse = mean_squared_error(y_test, pred) ** 0.5   # sqrt of MSE
```
`mean_squared_error` returns the *squared* error, so take the square root yourself
for RMSE in saturation units.

## Hint 3

The most important log comes from the forest's own `feature_importances_`
(aligned to `FEATURE_COLS` order):
```python
top_feature = FEATURE_COLS[int(np.argmax(rf.feature_importances_))]
return {'test_r2': test_r2, 'rmse': rmse, 'top_feature': top_feature}
```
Sanity-check on seed 42: `test_r2 ≈ 0.92`, `rmse ≈ 0.066`, and `top_feature`
should be `'RT'`. Archie's equation ties resistivity to water saturation, so a
tree model leans hardest on it. If you see `top_feature` come back as a density
or neutron log, double-check you trained on all four columns in `FEATURE_COLS`.

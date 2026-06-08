## Exercise 16.1: Predict Water Saturation
Extend `make_log_dataset` (or write your own generator) to include a `SW_core` column for water saturation, then train and evaluate a model to predict $S_w$ from the four logs. Report test R² and RMSE, and produce a cross-validated predicted-vs-actual crossplot. Which log turns out to be the most important predictor of saturation, and why? (Archie's equation links formation resistivity to water saturation, so think about which log that points to.)

---

We'll build the saturation analogue of the porosity model from this chapter. A
verified generator `make_sw_dataset(n=900, seed=42)` is embedded for you; it is
the **Sw-target twin** of `make_log_dataset`: it draws the same four wireline
logs (`GR`, `RHOB`, `NPHI`, `RT`), but the target column is `SW_core`, water
saturation in v/v. The physics that ties the logs to saturation is **Archie's
equation**, `RT = a·Rw / (φ^m · Sw^n)`, so deep resistivity `RT` carries the
saturation signal, while the height above the free-water level (which sets `Sw`)
is drawn **independently of lithology** on purpose. **Do not modify the embedded
generator or its constants.**

The constants are: `FEATURE_COLS = ['GR', 'RHOB', 'NPHI', 'RT']`,
`N_ESTIMATORS = 150`, `TEST_SIZE = 0.25`, `SEED = 42`.

Your task: write `predict_sw(df, seed=42)` that returns a dict:

1. Build `X = df[FEATURE_COLS].values` and `y = df['SW_core'].values`.
2. Split with
   `train_test_split(X, y, test_size=TEST_SIZE, random_state=seed)`.
3. Fit `RandomForestRegressor(n_estimators=N_ESTIMATORS, random_state=seed)`
   on the four logs to predict `SW_core`.
4. Predict on the held-out test set and compute:
   - `test_r2 = r2_score(y_test, pred)`
   - `rmse = mean_squared_error(y_test, pred) ** 0.5`
   - `top_feature = FEATURE_COLS[int(np.argmax(rf.feature_importances_))]`
5. Return `{'test_r2': test_r2, 'rmse': rmse, 'top_feature': top_feature}`.

Then call it once on the seed-42 dataset and expose three module-level scalars:

```python
result = predict_sw(make_sw_dataset())
sw_test_r2 = result['test_r2']
sw_rmse = result['rmse']
sw_top_feature = result['top_feature']
```

> **Think about it:** the model should score around `R² ≈ 0.92` with an RMSE of
> about `0.066` saturation units: strong, but a touch below the porosity model
> because saturation is the noisier target. The most important predictor comes
> out as **`RT`**: Archie's equation ties formation resistivity directly to
> water saturation, so a tree-based model that is free to weight any log will
> lean hardest on resistivity. Why does the same log dominate even on a fresh
> random realization of the field?

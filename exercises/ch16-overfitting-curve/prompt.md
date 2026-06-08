## Exercise 16.3: The Overfitting Curve
For a single `DecisionTreeRegressor`, sweep `max_depth` from 1 to 20. For each depth, record both the training R² and the 5-fold cross-validated R². Plot both curves against depth on one figure. Identify the depth where the model stops underfitting and starts overfitting (the "sweet spot" where the test curve peaks), and explain what each region of the plot means.

---

The verified `make_log_dataset` generator from this chapter is embedded for you
(**do not modify it.**) You also get the constants `FEATURE_COLS = ['GR', 'RHOB',
'NPHI', 'RT']` and `DEPTHS = list(range(1, 21))` (the `max_depth` values to sweep,
1 through 20).

Your task: write `overfitting_curve(df, depths=DEPTHS)` that returns a dict:

1. Build `X = df[FEATURE_COLS].values` and `y = df['PHI_core'].values`.
2. For each `d` in `depths`:
   - Fit `DecisionTreeRegressor(max_depth=d, random_state=0)` on the **full**
     `X, y` and record its **training** R² (`r2_score(y, tree.predict(X))`).
   - 5-fold cross-validate a fresh tree of the same depth and record the mean:
     `cross_val_score(DecisionTreeRegressor(max_depth=d, random_state=0), X, y,
     cv=KFold(5, shuffle=True, random_state=0), scoring="r2").mean()`.
3. Find `best_depth`, the depth with the **highest cross-validated R²**
   (`list(depths)[int(np.argmax(cv_r2))]`).
4. Return `{'train_r2': train_r2, 'cv_r2': cv_r2, 'best_depth': best_depth}`.

Then call it once and expose three module-level values:

```python
curve = overfitting_curve(make_log_dataset())
train_curve = curve['train_r2']
cv_curve = curve['cv_r2']
best_depth = curve['best_depth']
```

> **Think about it:** the training R² climbs steadily toward `1.0` as the tree is
> allowed to grow: a depth-20 tree can memorise nearly every training point. The
> cross-validated R² tells the honest story: it rises, **peaks around max_depth =
> 6** (`R² ≈ 0.86`), then *falls* as the deeper trees start fitting noise. The gap
> between the two curves is the variance the model is wasting on memorisation.
> Why is the most accurate tree on the training data not the one you would ship?

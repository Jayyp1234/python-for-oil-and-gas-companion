# Hints

## Hint 1

`add_domain_features` must not change the DataFrame you were handed. Start with
`out = df.copy()` and add columns to `out`, then `return out`. The three columns
are plain arithmetic on existing channels (no ROP anywhere):

```python
out["Torque/Depth"] = out["Torque (ft-lbs)"] / out["Depth (ft)"]
out["WOB*RPM"]      = out["WOB (klbf)"] * out["RPM"]
out["Torque/WOB"]   = out["Torque (ft-lbs)"] / (out["WOB (klbf)"] * 1000.0)
```

The `*1000.0` converts WOB from klbf to lbf, the same convention `compute_mse`
uses. `compute_mse` itself stays out of the feature set; it depends on ROP, and
feeding the target back in as a feature would be leakage.

## Hint 2

`train_rop_model` uses a **depth-based** split, not a random one. Everything
shallower than `split_depth` trains the model; everything `>=` is the unseen test
formation:

```python
train_mask = (df["Depth (ft)"] < split_depth).values
test_mask  = (df["Depth (ft)"] >= split_depth).values
X = df[features].values ; y = df[TARGET].values
model = GradientBoostingRegressor(n_estimators=200, max_depth=5,
                                  learning_rate=0.1, random_state=random_state)
model.fit(X[train_mask], y[train_mask])
y_pred = model.predict(X[test_mask])
return {"test_r2": float(r2_score(y[test_mask], y_pred)),
        "test_mae": float(mean_absolute_error(y[test_mask], y_pred))}
```

Pass `random_state` straight through so two runs give identical numbers.

## Hint 3

Wire up the outputs and don't be alarmed by the sign of R²:

```python
df_feat = add_domain_features(drilling_data)
AUG_FEATURES = BASE_FEATURES + ["Torque/Depth", "WOB*RPM", "Torque/WOB"]
result_base = train_rop_model(df_feat, BASE_FEATURES)
result_aug  = train_rop_model(df_feat, AUG_FEATURES)
r2_base = result_base["test_r2"]   # ~ -7.39
r2_aug  = result_aug["test_r2"]    # ~ -5.61  (higher = less bad)
```

Both R² values are negative. The test set is a deeper formation the model never
saw, so it can't beat guessing the training mean. The grade is on the *relative*
win: the engineered features should push `r2_aug` above `r2_base` and pull the
augmented MAE below the base MAE. If your numbers come out positive, you probably
used a random split instead of the depth-based one.

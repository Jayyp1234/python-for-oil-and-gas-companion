# Hints

## Hint 1

The honest protocol is exactly what Project 1 did: score on a well the model
never trained on, looped over every well so nothing is wasted:
```python
def leave_one_well_out_r2(field):
    preds, truth = [], []
    for k in range(len(field)):
        train = pd.concat([field[j] for j in range(len(field)) if j != k], ignore_index=True)
        model = RandomForestRegressor(n_estimators=N_ESTIMATORS, random_state=0).fit(feats(train), train.PHI_true)
        preds.append(model.predict(feats(field[k])))
        truth.append(field[k].PHI_true.values)
    return float(r2_score(np.concatenate(truth), np.concatenate(preds)))
```

## Hint 2

The leaky protocol pools every well's rows and splits at random, so a sample at
9,103 ft can train the model that is then tested at 9,103.5 ft in the same well:
```python
def pooled_random_split_r2(field):
    pool = pd.concat(field, ignore_index=True)
    Xtr, Xte, ytr, yte = train_test_split(feats(pool), pool.PHI_true.values, test_size=0.25, random_state=0)
    model = RandomForestRegressor(n_estimators=N_ESTIMATORS, random_state=0).fit(Xtr, ytr)
    return float(r2_score(yte, model.predict(Xte)))
```

## Hint 3

Call both on `FIELD`:
```python
honest_r2 = leave_one_well_out_r2(FIELD)   # ~ 0.855
leaky_r2  = pooled_random_split_r2(FIELD)  # ~ 0.924
```
The pooled R² comes back about **0.07 higher**, but the model is identical. The
extra points are leakage: each well carries a smooth tool drift, and the random
split lets the model see that well's drift in training before being "tested" on
the same well. The honest score is lower because it measures the only thing that
matters: does the model work on the *next* well, which it has never seen.

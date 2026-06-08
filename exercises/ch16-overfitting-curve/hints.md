# Hints

## Hint 1

Build the features and target once from the constants, then loop over `depths`.
Inside the loop you need **two** numbers per depth: a training score and a
cross-validated score:
```python
X = df[FEATURE_COLS].values
y = df['PHI_core'].values
train_r2, cv_r2 = [], []
for d in depths:
    ...
```

## Hint 2

The training score fits and scores on the *same* data (that is what makes it
optimistic); the cross-validated score never tests on data it trained on:
```python
tree = DecisionTreeRegressor(max_depth=d, random_state=0)
tree.fit(X, y)
train_r2.append(r2_score(y, tree.predict(X)))               # in-sample (optimistic)
cv = cross_val_score(DecisionTreeRegressor(max_depth=d, random_state=0),
                     X, y, cv=KFold(5, shuffle=True, random_state=0),
                     scoring="r2").mean()                    # honest
cv_r2.append(cv)
```
Pass a *fresh* `DecisionTreeRegressor(...)` to `cross_val_score`; it clones and
refits it on each fold.

## Hint 3

The sweet spot is wherever the cross-validated curve peaks:
```python
best_depth = list(depths)[int(np.argmax(cv_r2))]
return {'train_r2': train_r2, 'cv_r2': cv_r2, 'best_depth': best_depth}
```
Sanity check: `train_r2` climbs toward `1.0`, `cv_r2` peaks near `0.86` at
`best_depth = 6`, then declines. If your `cv_r2` only ever rises, you are
probably scoring on the training data instead of cross-validating.

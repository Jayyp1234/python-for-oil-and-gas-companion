# Hints

## Hint 1

The dataset already has five classes; your job is to train on it and read off
*per-class* recall. Set up features and labels, then split with stratification so
the rare classes (gas at ~7%, coal at ~3%) survive in both halves:
```python
X = df[FEATURE_COLS].values
y = df['facies'].values
X_tr, X_te, y_tr, y_te = train_test_split(
    X, y, test_size=0.25, random_state=seed, stratify=y)
```

## Hint 2

Fit the forest and predict, then pull recall for one class at a time with
`labels=[...]`:
```python
rf = RandomForestClassifier(n_estimators=N_ESTIMATORS, random_state=seed)
rf.fit(X_tr, y_tr)
pred = rf.predict(X_te)
coal_recall = recall_score(y_te, pred, labels=[COAL], average="macro")  # COAL = 4
gas_recall  = recall_score(y_te, pred, labels=[GAS],  average="macro")  # GAS  = 2
```
Recall for a single class is just "of the feet that really were this facies, how
many did the model catch?"

## Hint 3

Return the dict and expose the two scalars:
```python
return {'coal_recall': coal_recall, 'gas_recall': gas_recall}
```
Sanity check on the default data: `coal_recall ≈ 1.0`, `gas_recall ≈ 0.5`. Coal,
even though it is rare, is caught almost perfectly because its low density and
high resistivity make it unmistakable, while the gas sand keeps hiding in the
brine-sand cloud. If your coal recall comes back low, check you trained on all
four logs and used `stratify=y` so coal actually appears in the test split.

## Exercise 17.4: A Fifth Facies
Add a "Coal" class to `make_facies_dataset` (very low density ~1.6 g/cc, high resistivity, low gamma ray) at 3% abundance. Retrain and evaluate. Is coal easy or hard to classify, and why? Compare its recall to the gas sand's, and explain what makes a rare class easy (a distinct log signature) versus hard (overlap with a common neighbour).

---

The fifth facies has been added for you. A verified generator
`make_facies_with_coal(n=1600, seed=11, coal_p=0.03)` is embedded; it is the
chapter's four-facies set plus a rare **Coal** class (~3%) whose log signature is
deliberately *distinct*: very low bulk density (~1.5 g/cc), low gamma ray, high
resistivity. **Do not modify the embedded generator or `CENTROIDS`.** The
constants are `FEATURE_COLS = ['GR', 'RHOB', 'NPHI', 'RT']`, `N_ESTIMATORS = 150`,
`GAS = 2`, and `COAL = 4`.

Your task: write `evaluate_facies(df, seed=0)` that returns a dict:

1. Build `X = df[FEATURE_COLS].values` and `y = df['facies'].values`.
2. Split with `train_test_split(X, y, test_size=0.25, random_state=seed,
   stratify=y)` (stratifying keeps the rare classes in both halves).
3. Fit `RandomForestClassifier(n_estimators=N_ESTIMATORS, random_state=seed)`.
4. Predict on the test set and compute **per-class recall** for the two rare
   facies:
   - `coal_recall = recall_score(y_te, pred, labels=[COAL], average="macro")`
   - `gas_recall  = recall_score(y_te, pred, labels=[GAS], average="macro")`
5. Return `{'coal_recall': coal_recall, 'gas_recall': gas_recall}`.

Then call it once and expose two module-level scalars:

```python
res = evaluate_facies(make_facies_with_coal())
coal_recall = res['coal_recall']
gas_recall = res['gas_recall']
```

> **Think about it:** coal is about as rare as the gas sand, yet the model catches
> nearly **all** of it (`recall ≈ 1.0`) while still missing about half the gas
> (`recall ≈ 0.5`). Rarity alone is not what makes a class hard; *overlap* is.
> Coal sits alone in log space, so even a handful of examples pins it down; the
> gas sand hides inside the brine-sand cloud, so no amount of rebalancing
> conjures a boundary that is not there. What does that tell you about when to
> chase more data versus better features for a class you keep missing?

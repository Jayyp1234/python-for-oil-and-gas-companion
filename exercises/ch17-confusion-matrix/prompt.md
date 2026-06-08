## Exercise 17.2: Reading a Confusion Matrix
Train both the logistic baseline and the random forest, and print each one's confusion matrix and per-class F1. Which facies pair is most often confused by *each* model, and is it the same pair? Explain, from the density-neutron crossplot, why that confusion is petrophysically reasonable rather than a model bug.

---

The graded task is the heart of that exercise: turn a confusion matrix into a
single, actionable fact: **which facies does each model most often confuse?**

The verified OML-58 facies generator (`FACIES`, `CENTROIDS`,
`make_facies_dataset`) is embedded for you under a *do-not-edit* banner, along
with the exact train/test split and the two models the chapter builds:

```python
rock = make_facies_dataset()                    # n=1500, seed=11
X = rock[["GR", "RHOB", "NPHI", "RT"]].values
y = rock["facies"].values
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=0, stratify=y)

baseline = make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000)).fit(X_train, y_train)
forest   = RandomForestClassifier(n_estimators=200, random_state=0).fit(X_train, y_train)
```

(The chapter uses 300 trees; we use 200 here to stay inside the grader's time
budget; the most-confused pair is unchanged.)

Your task:

1. Write `most_confused_pair(model, X_test, y_test) -> (str, str)`:
   - Compute `cm = confusion_matrix(y_test, model.predict(X_test))` over the
     four classes `0..3`.
   - **Zero out the diagonal** (the correct calls) so only mistakes remain:
     `off = cm - np.diag(np.diag(cm))`.
   - Find the single largest off-diagonal cell with
     `np.unravel_index(np.argmax(off), off.shape)`. That gives
     `(true_idx, pred_idx)`.
   - Return `(FACIES[true_idx], FACIES[pred_idx])`, a
     **`(true_name, predicted_name)`** tuple naming the most-often-confused
     pair. On ties, `argmax` picks the first (row-major) cell; that is fine.

2. Call your helper on both fitted models and bind the outputs the tests read:

```python
baseline_pair = most_confused_pair(baseline, X_test, y_test)
forest_pair   = most_confused_pair(forest,   X_test, y_test)
same_pair     = (baseline_pair == forest_pair)
```

> **Think about it:** both the linear baseline and the forest trip on the *same*
> ambiguous pair: the model keeps reading one facies as another. Look at the
> density–neutron crossplot in the chapter: the two facies overlap in log space,
> so the confusion is petrophysically reasonable, not a coding bug. Why does a
> rare, overlapping facies stay hard even when you swap a linear model for a
> non-linear ensemble?

# Hints

## Hint 1

The confusion matrix is a 4×4 grid: rows are the *true* facies, columns are the
*predicted* facies. The diagonal `cm[i, i]` is correct calls; you do not care
about those. Build it with the model's predictions:
```python
cm = confusion_matrix(y_test, model.predict(X_test))
```
Everything off the diagonal is a mistake; your job is to find the biggest one.

## Hint 2

Zero out the diagonal so only mistakes remain, then take the argmax. Because
`argmax` works on a flattened array, use `np.unravel_index` to turn that single
index back into `(row, col) = (true_idx, pred_idx)`:
```python
off = cm - np.diag(np.diag(cm))
true_idx, pred_idx = np.unravel_index(np.argmax(off), off.shape)
return (FACIES[true_idx], FACIES[pred_idx])
```
The row is what the rock *actually was*; the column is what the model *called*
it. Return them in that `(true, predicted)` order.

## Hint 3

Call your helper on both fitted models and compare:
```python
baseline_pair = most_confused_pair(baseline, X_test, y_test)
forest_pair   = most_confused_pair(forest,   X_test, y_test)
same_pair     = (baseline_pair == forest_pair)
```
Both should come back `("Siltstone", "Brine Sand")`, and `same_pair` should be
`True`. If your indices look swapped (e.g. `("Brine Sand", "Siltstone")`), you
have rows and columns reversed: the *true* facies is the row of the confusion
matrix, the *predicted* facies is the column.

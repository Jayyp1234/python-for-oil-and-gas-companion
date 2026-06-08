## Exercise 19.4: Blind-Well Honesty
Project 1 scored porosity on a *held-out well* for a reason. Reproduce both protocols on a field whose logs carry realistic per-well tool drift: an honest **leave-one-well-out** R² (train on the other wells, predict each held-out well in turn) and a **pooled random-row split** R² (shuffle every well's samples together, then split). The random split reports a markedly higher R²; the apparent accuracy *inflates* by several points even though the model is no better. Explain to a colleague what the pooled split is silently leaking, and why taking its number into a reserves meeting is how a model that has never been tested gets trusted.

---

Project 1 scored porosity on a **held-out well**, not on a random sample of rows,
and called a 0.99 R² a red flag. This exercise shows you the trap it was avoiding.

The embedded field (`FIELD`) is five wells whose logs carry realistic **per-well
tool drift**, a smooth systematic offset unique to each well, exactly the thing
a model cannot learn from one well and apply to the next. You evaluate the same
porosity model two ways and watch one of them lie.

The generator, `feats`, `N_ESTIMATORS`, and `FIELD` are in the **do-not-edit**
block. Write **two functions** and **two module-level values**:

```python
def leave_one_well_out_r2(field):
    '''HONEST: train on the other wells, predict each held-out well in turn,
    pool the predictions, score one R2.'''

def pooled_random_split_r2(field):
    '''LEAKY: shuffle every well's samples together, then split rows at random.'''
```

**Exact procedure:**

1. In `leave_one_well_out_r2`, loop over each well index `k`: train a
   `RandomForestRegressor(n_estimators=N_ESTIMATORS, random_state=0)` on
   `pd.concat` of the **other** wells (features via `feats`, target `PHI_true`),
   predict the held-out well `k`, and collect predictions and truths. Return one
   `r2_score` over all pooled predictions.
2. In `pooled_random_split_r2`, `pd.concat` all wells, then
   `train_test_split(feats(pool), pool.PHI_true.values, test_size=0.25, random_state=0)`,
   fit the same forest on the training rows, and return the test `r2_score`.
3. `honest_r2 = leave_one_well_out_r2(FIELD)`; `leaky_r2 = pooled_random_split_r2(FIELD)`.

Expose exactly: `leave_one_well_out_r2`, `pooled_random_split_r2`, `honest_r2`, `leaky_r2`.

> **Think about it:** the pooled split reports R² about **0.07 higher** than the
> honest one, not because the model is better, but because each test sample has
> a depth-neighbour from the *same well* (same tool drift) sitting in the training
> set. The model never had to generalize to an unseen well, which is the only
> thing the next well actually asks of it. Which number would you stake a
> perforation decision on?

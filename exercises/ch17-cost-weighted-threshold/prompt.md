## Exercise 17.1: The Cost-Weighted Threshold
Using the trained forest's gas-sand probabilities, find the threshold that maximises gas recall while keeping precision at or above 0.60. Then suppose a missed gas zone costs \$2M in bypassed reserves and a false alarm costs \$50k for a confirmation log. Write the expected-cost expression as a function of threshold over the test set, find the cost-minimising threshold, and state it. Does it match the recall-maximising one, and why might an asset manager still overrule it?

---

The chapter leaves the threshold as a *discussion*: "which way to lean is an
engineering decision." Here you turn that judgement into a **number you can
defend in a partner meeting** by attaching a dollar cost to each kind of mistake
and letting the cost pick the operating point.

On OML 58 the asset team prices the two error types like this:

- A **missed gas foot** (true gas the model fails to flag) bypasses pay worth
  `COST_MISS = 2_000_000` dollars.
- A **false gas call** (a flagged foot that is not gas) costs one more
  confirmation log: `COST_FALSE_ALARM = 50_000` dollars.

A missed pay zone is **40× costlier** than a false alarm, so the break-even
threshold lives well below the default 0.5. The verified `make_facies_dataset`
generator, the `FACIES` / `CENTROIDS` constants, and the trained forest are
embedded for you. **Do not modify them or re-derive the physics.** The setup is
already run at module scope:

```python
rock = make_facies_dataset()
X = rock[['GR','RHOB','NPHI','RT']].values
y = rock['facies'].values
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=0, stratify=y)
forest = RandomForestClassifier(n_estimators=200, random_state=0).fit(X_train, y_train)
```

`GAS = 2` is the gas-sand class index.

Your tasks:

1. Write `cost(threshold, gas_proba, is_gas) -> float`:
   - `gas_proba` is the forest's gas-sand probability for every test foot
     (`forest.predict_proba(X_test)[:, 2]`, a 1-D array).
   - `is_gas` is the boolean truth (`y_test == GAS`).
   - **Flag** every foot with `gas_proba >= threshold`.
   - `missed_gas` = count of true-gas feet that were **not** flagged.
   - `false_alarms` = count of flagged feet that are **not** gas.
   - Return `float(COST_MISS * missed_gas + COST_FALSE_ALARM * false_alarms)`.

2. Write `best_threshold(gas_proba, is_gas, grid=None) -> (float, float)`:
   - If `grid is None`, use `grid = np.round(np.arange(0.02, 0.601, 0.01), 2)`.
   - Evaluate `cost(t, gas_proba, is_gas)` over every `t` in `grid`.
   - Return `(best_t, best_cost)` for the cost-**minimising** `t`. On ties pick
     the **lowest** `t` (use `np.argmin`, which returns the first minimum).

3. At module scope, compute exactly these output variables:
   ```python
   gas_proba = forest.predict_proba(X_test)[:, 2]
   is_gas = (y_test == GAS)
   best_t, best_cost = best_threshold(gas_proba, is_gas)
   cost_at_half = cost(0.5, gas_proba, is_gas)
   ```

> **Think about it:** the default 0.5 cut-off leaves `cost_at_half` in the *tens
> of millions* of dollars, almost all of it bypassed pay, because the forest
> only catches about half the gas at 0.5. The cost-minimising `best_t` lands far
> below 0.5 (down in the low-precision / high-recall band) and slashes the cost
> by roughly 6×. Why do these asymmetric costs push the threshold *down*, and why
> does the optimum stop short of zero instead of flagging every foot as gas?

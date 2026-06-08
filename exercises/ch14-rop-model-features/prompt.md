## Exercise 14.6: ROP Model with Domain Features
Build an ROP prediction model that includes engineered features: MSE, depth-normalized torque (torque/depth), specific energy ratio, and bit run footage. Compare the model's accuracy with and without these features.

---

The full 5,000-record OML-58 drilling log is embedded for you, generated VERBATIM
from the chapter (`np.random.seed(42)`), along with the verified `compute_mse`
function. **Do not modify the data generator, `compute_mse`, or the constants.**
build only the two functions below on top of them.

The chapter trains its ROP model on five raw channels and validates it with a
**depth-based split**: train on everything *above* `SPLIT_DEPTH = 7000 ft`, then
test on the deeper, *unseen hard formation*. That is honest extrapolation into
rock the model never saw, so the test R² is strongly **negative**. And that is
the point. Your job is to show that a few **engineered domain features** make the
extrapolation *less bad* (higher R², lower MAE) without leaking the target.

Constants (already embedded):
`BIT_DIAMETER = 8.5`, `SPLIT_DEPTH = 7000`,
`BASE_FEATURES = ['WOB (klbf)', 'RPM', 'Torque (ft-lbs)', 'SPP (psi)', 'Depth (ft)']`,
`TARGET = 'ROP (ft/hr)'`.

Your tasks:

1. Write `add_domain_features(df, db=BIT_DIAMETER)`. Return a **copy** of `df`
   with three new columns (do **not** mutate the caller's DataFrame):
   - `'Torque/Depth'` = `Torque (ft-lbs)` / `Depth (ft)` (depth-normalized torque).
   - `'WOB*RPM'` = `WOB (klbf)` * `RPM`, a mechanical-power proxy.
   - `'Torque/WOB'` = `Torque (ft-lbs)` / (`WOB (klbf)` * 1000.0), specific-torque
     ratio (WOB converted klbf → lbf, matching the `compute_mse` convention).
   None of these touch `ROP (ft/hr)`, so there is **no target leakage**. (`compute_mse`
   *does* use ROP, so it is embedded only to demonstrate the verified function; it
   is deliberately **not** a model feature.)

2. Write `train_rop_model(df, features, split_depth=SPLIT_DEPTH, random_state=42)`.
   Use a depth-based split (`Depth (ft) < split_depth` is train, `>=` is test),
   fit `GradientBoostingRegressor(n_estimators=200, max_depth=5, learning_rate=0.1,
   random_state=random_state)` on `df[features]` → `df[TARGET]`, predict the test
   set, and return the dict `{'test_r2': <float>, 'test_mae': <float>}`.

Then build these exact output variables:
- `df_feat = add_domain_features(drilling_data)`
- `AUG_FEATURES = BASE_FEATURES + ['Torque/Depth', 'WOB*RPM', 'Torque/WOB']`
- `result_base = train_rop_model(df_feat, BASE_FEATURES)`
- `result_aug = train_rop_model(df_feat, AUG_FEATURES)`
- `r2_base = result_base['test_r2']`  (a float)
- `r2_aug = result_aug['test_r2']`  (a float)

> **Think about it:** both R² values come out *negative* here. The test set is a
> formation the model never trained on, so it cannot do better than guessing the
> training mean. The win is *relative*: the engineered features should make
> `r2_aug` **higher** (less negative) and the augmented MAE **lower** than the base
> model. Why would a depth-normalized torque ratio help a tree extrapolate into
> deeper rock when the raw torque channel alone does not?

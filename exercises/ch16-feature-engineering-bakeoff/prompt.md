## Exercise 16.2: Feature Engineering Bake-Off
Starting from the four raw logs, engineer at least three new features (e.g. density porosity, neutron–density separation, log resistivity, a gamma-ray shale index). Using 5-fold cross-validation, compare: (a) raw logs only, (b) engineered features only, (c) raw + engineered. Report mean ± std R² for each. Does feature engineering help a **random forest** as much as it helps a **linear model**? Explain why or why not.

---

We'll run the bake-off as a head-to-head between a **linear model** and a
**random forest**, on the same five-fold cross-validation, to settle the
question the book asks: *does feature engineering help the forest as much as it
helps the linear model?*

The verified `make_log_dataset` generator is embedded for you under a **"do not
edit"** banner. Do not modify it. The constants are also fixed:

```python
RAW_COLS = ["GR", "RHOB", "NPHI", "RT"]
ENG_COLS = ["DPHI", "logRT", "N_D_sep", "RHOB_NPHI"]
N_ESTIMATORS = 150
```

Every score uses the **same** splitter: `KFold(5, shuffle=True, random_state=0)`.

### Task 1: `add_engineered_features(df)`

Return a **copy** of `df` with **exactly four** new columns, each a piece of
petrophysics a linear model cannot invent on its own:

| column      | formula                                              | meaning                                   |
|-------------|------------------------------------------------------|-------------------------------------------|
| `DPHI`      | `(2.65 - RHOB) / (2.65 - 1.0)`                       | sandstone density porosity                |
| `logRT`     | `np.log10(RT)`                                       | resistivity, linearised                   |
| `N_D_sep`   | `NPHI - DPHI`                                         | neutron–density separation (gas/shale)    |
| `RHOB_NPHI` | `(RHOB - RHOB.mean()) * (NPHI - NPHI.mean())`         | centered gas-effect **interaction product** |

`RHOB_NPHI` is the one a linear model genuinely cannot form by itself: it is the
*product* of two logs, the only way a straight-line model can read density and
neutron **jointly** to catch the gas effect (where the two logs move in opposite
directions).

### Task 2: `bakeoff(df)`

Return a dict with four **5-fold mean CV R²** scores:
`{"lin_raw", "lin_aug", "rf_raw", "rf_aug"}`.

- `lin_*` uses `make_pipeline(StandardScaler(), LinearRegression())`.
- `rf_*` uses `RandomForestRegressor(n_estimators=150, random_state=0)`.
- `*_raw` scores `RAW_COLS`; `*_aug` scores `RAW_COLS + ENG_COLS`.
- the target is `df["PHI_core"]`.
- each score is
  `cross_val_score(pipe, X, y, cv=KFold(5, shuffle=True, random_state=0), scoring="r2").mean()`.

### Output variables the tests read

```python
scores      = bakeoff(add_engineered_features(make_log_dataset()))
lin_raw_r2  = scores["lin_raw"]
lin_aug_r2  = scores["lin_aug"]
rf_raw_r2   = scores["rf_raw"]
rf_aug_r2   = scores["rf_aug"]
```

> **Think about it:** the linear model gets a real lift from the engineered
> columns (especially the `RHOB*NPHI` product), but the forest barely moves;
> it already reads the raw logs *jointly* through its splits, so handing it
> pre-computed interactions tells it little it did not already know. That gap,
> engineering lifts the linear model more than the forest, is the lesson this
> exercise is built to prove.

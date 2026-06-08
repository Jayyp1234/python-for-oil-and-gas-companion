# Hints

## Hint 1

`add_engineered_features` should **not** mutate the caller's frame. Start with
`out = df.copy()` and add the four columns to `out`. Build them in order so each
can use the previous one: `DPHI` first, then `N_D_sep = NPHI - DPHI` can reuse
it. The interaction column is the *centered* product:
```python
out["RHOB_NPHI"] = (out["RHOB"] - out["RHOB"].mean()) * (out["NPHI"] - out["NPHI"].mean())
```
Centering each log before multiplying keeps the product on a sane scale; a linear
model cannot form this term from `RHOB` and `NPHI` alone.

## Hint 2

In `bakeoff`, every score shares the **same** splitter object idea: always
`KFold(5, shuffle=True, random_state=0)`. A small helper keeps it honest:
```python
y  = df["PHI_core"].values
kf = KFold(5, shuffle=True, random_state=0)

def cv(pipe, cols):
    return cross_val_score(pipe, df[cols].values, y, cv=kf, scoring="r2").mean()
```
Then call it four times: linear vs forest, raw vs augmented.

## Hint 3

The two estimators:
```python
lin = lambda: make_pipeline(StandardScaler(), LinearRegression())
rf  = lambda: RandomForestRegressor(n_estimators=N_ESTIMATORS, random_state=0)
```
Build a **fresh** estimator for each of the four calls (don't reuse a fitted one),
and return
```python
return {"lin_raw": cv(lin(), RAW_COLS),
        "lin_aug": cv(lin(), RAW_COLS + ENG_COLS),
        "rf_raw":  cv(rf(),  RAW_COLS),
        "rf_aug":  cv(rf(),  RAW_COLS + ENG_COLS)}
```
Sanity check: `lin_aug` should beat `lin_raw` by about 0.008 R²; the forest's two
scores should land within ~0.001 of each other.

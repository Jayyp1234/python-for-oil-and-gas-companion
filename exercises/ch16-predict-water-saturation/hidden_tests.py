import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error


# ── (a) FRESH SEED: a realization the visible test never touched ─────────
# The visible test only ran seed=42. A hardcoded seed-42 answer cannot match
# the seed-7 R2, but Archie still makes RT the dominant predictor here too.
_fresh = predict_sw(make_sw_dataset(seed=7), seed=7)
expect(_fresh['test_r2'], 0.93, tol={"abs": 0.03},
       name="fresh seed=7: RF still predicts Sw with R2 ~ 0.93",
       hint="The mapping transfers across realizations of the field.")
expect(_fresh['top_feature'], "RT",
       name="fresh seed=7: resistivity is still the top predictor",
       hint="Archie holds on every realization, not just seed 42.")


# ── (b) INDEPENDENT RECOMPUTE on seed 42: defeat a returned constant ─────
# Rebuild the identical split + forest from scratch and recompute the metrics.
# The student's reported numbers must BE the genuine model output.
_df42 = make_sw_dataset()
_X = _df42[FEATURE_COLS].values
_y = _df42['SW_core'].values
_Xtr, _Xte, _ytr, _yte = train_test_split(
    _X, _y, test_size=TEST_SIZE, random_state=42)
_rf = RandomForestRegressor(n_estimators=150, random_state=42)
_rf.fit(_Xtr, _ytr)
_pred = _rf.predict(_Xte)
_recomputed_r2 = r2_score(_yte, _pred)
_recomputed_rmse = mean_squared_error(_yte, _pred) ** 0.5

expect(result['test_r2'], _recomputed_r2, tol={"rel": 1e-6},
       name="reported R2 matches an independent from-scratch recompute",
       hint="test_r2 must be the genuine model score, not a constant.")
expect(result['rmse'], _recomputed_rmse, tol={"rel": 1e-6},
       name="reported RMSE matches an independent from-scratch recompute")


# ── (c-i) RELATIONSHIP: the model beats a predict-the-mean baseline ──────
# Predicting the train mean for every test row scores ~0 R2. The forest must
# beat that by a wide margin -- a returned constant (with R2 ~0) fails here.
_baseline_r2 = r2_score(_yte, np.full_like(_yte, _ytr.mean()))
expect_true(result['test_r2'] > _baseline_r2 + 0.3,
            name="RF beats predict-the-mean by a wide margin",
            hint="A model that learns the logs explains far more than the mean.")


# ── (c-ii) RELATIONSHIP: RT dominates the Archie saturation signal ───────
# On the fresh seed, recompute feature importances independently. RT must be
# both the maximum AND carry more than half the total importance.
_df7 = make_sw_dataset(seed=7)
_X7 = _df7[FEATURE_COLS].values
_y7 = _df7['SW_core'].values
_Xtr7, _Xte7, _ytr7, _yte7 = train_test_split(
    _X7, _y7, test_size=TEST_SIZE, random_state=7)
_rf7 = RandomForestRegressor(n_estimators=150, random_state=7)
_rf7.fit(_Xtr7, _ytr7)
_imp = dict(zip(FEATURE_COLS, _rf7.feature_importances_))
expect_true(_imp['RT'] > 0.5 and _imp['RT'] == max(_imp.values()),
            name="resistivity carries the saturation signal (importance > 0.5)",
            hint="Archie's RT-Sw link makes resistivity the dominant split feature.")


# ── (c-iii) RELATIONSHIP: rmse is the honest sqrt-MSE of the predictions ─
expect(result['rmse'] ** 2, mean_squared_error(_yte, _pred), tol={"rel": 1e-6},
       name="rmse squared equals the test mean_squared_error",
       hint="rmse must be sqrt(MSE) of the same held-out predictions.")

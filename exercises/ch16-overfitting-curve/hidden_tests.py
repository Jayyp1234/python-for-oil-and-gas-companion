import numpy as np
from sklearn.tree import DecisionTreeRegressor
from sklearn.model_selection import cross_val_score, KFold
from sklearn.metrics import r2_score


# ── (a) FRESH SEED: recompute the curve on a different field realization ─
# A curve hardcoded for the seed-42 dataset cannot match a seed-7 recompute.
fresh = overfitting_curve(make_log_dataset(seed=7))
expect(len(fresh['train_r2']), len(DEPTHS), name="fresh seed: train curve has one R2 per depth")

# Independently rebuild the seed-7 curves WITHOUT calling overfitting_curve.
_df7 = make_log_dataset(seed=7)
_X7 = _df7[FEATURE_COLS].values
_y7 = _df7['PHI_core'].values
_tr7, _cv7 = [], []
for _d in DEPTHS:
    _m = DecisionTreeRegressor(max_depth=_d, random_state=0).fit(_X7, _y7)
    _tr7.append(r2_score(_y7, _m.predict(_X7)))
    _cv7.append(cross_val_score(DecisionTreeRegressor(max_depth=_d, random_state=0),
                _X7, _y7, cv=KFold(5, shuffle=True, random_state=0), scoring="r2").mean())
expect_true(np.allclose(fresh['train_r2'], _tr7, atol=1e-9),
            name="fresh seed: train curve matches an independent recompute")
expect_true(np.allclose(fresh['cv_r2'], _cv7, atol=1e-6),
            name="fresh seed: cv curve matches an independent recompute")
expect(fresh['best_depth'], DEPTHS[int(np.argmax(_cv7))],
       name="fresh seed: best_depth matches the independent cv argmax")

# ── (b) BIAS-VARIANCE RELATIONSHIPS (a flat/constant curve cannot pass) ──
_tr = np.asarray(train_curve, dtype=float)
_cv = np.asarray(cv_curve, dtype=float)

expect_true(np.all(np.diff(_tr) >= -1e-9),
            name="training R2 is non-decreasing as depth grows (more capacity)",
            hint="A deeper tree always fits the training data at least as well.")

_peak = int(np.argmax(_cv))
expect_true(0 < _peak < len(_cv) - 1,
            name="cross-val R2 rises then falls -- a real interior sweet spot",
            hint="underfit on the shallow side, overfit on the deep side")

# The train-minus-cv gap widens as the tree overfits.
expect_true((_tr[-1] - _cv[-1]) > (_tr[0] - _cv[0]) + 0.10,
            name="the train-minus-cv gap widens with depth (overfitting variance)")

# best_depth really is the cv argmax of the returned curve.
expect(best_depth, DEPTHS[int(np.argmax(_cv))],
       name="best_depth equals the argmax of the returned cv curve")

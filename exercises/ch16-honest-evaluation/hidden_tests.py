import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score
from sklearn.model_selection import KFold


# ── (a) FRESH SEED: a dict hardcoded for the seed-0 dataset cannot pass ──
# Re-run the whole protocol on a different well realization (seed=11) and
# re-assert the two relationships the exercise teaches.
evald2 = evaluate_three_ways(make_log_dataset(seed=11), seed=11)
expect_true({"dishonest", "honest_test", "cv"} <= set(evald2),
            name="fresh seed: evaluate_three_ways returns the three keys")

# Independently RECOMPUTE the seed-11 answers a second way and compare. Because this
# realization differs from the seed-0 anchors the visible tests use, no fixed constant
# can satisfy it -- this is the real anti-hardcode lock.
_df11 = make_log_dataset(seed=11)
_X11 = _df11[FEATURE_COLS].values
_y11 = _df11["PHI_core"].values
_rf11 = RandomForestRegressor(n_estimators=N_ESTIMATORS, random_state=11).fit(_X11, _y11)
expect(evald2["dishonest"], r2_score(_y11, _rf11.predict(_X11)), tol={"rel": 1e-6},
       name="fresh seed: dishonest matches an independent full-data fit-and-score")
_cv11 = []
for _tr, _te in KFold(5, shuffle=True, random_state=0).split(_X11):
    _m = RandomForestRegressor(n_estimators=N_ESTIMATORS, random_state=11).fit(_X11[_tr], _y11[_tr])
    _cv11.append(r2_score(_y11[_te], _m.predict(_X11[_te])))
expect(evald2["cv"], float(np.mean(_cv11)), tol={"rel": 1e-3},
       name="fresh seed: cv matches an independent manual 5-fold")

expect_true(evald2["dishonest"] - evald2["honest_test"] > 0.04,
            name="fresh seed: same-data evaluation overstates field performance",
            hint="The leak inflates the score on any dataset, not just seed 0.")
expect(evald2["honest_test"], evald2["cv"], tol={"abs": 0.03},
       name="fresh seed: held-out test and cross-val tell the same honest story")

# ── (b) INDEPENDENT RECOMPUTE: rebuild the answers a second way ──────────
evald0 = evaluate_three_ways(make_log_dataset(), seed=0)

_df = make_log_dataset()
_X = _df[FEATURE_COLS].values
_y = _df["PHI_core"].values

# Recompute the 5-fold CV from scratch with a manual loop over the SAME splits.
# A 'return <constant>' cannot match a genuine cross-validation mean.
_fold_scores = []
for _tr, _te in KFold(5, shuffle=True, random_state=0).split(_X):
    _rf = RandomForestRegressor(n_estimators=N_ESTIMATORS, random_state=0)
    _rf.fit(_X[_tr], _y[_tr])
    _fold_scores.append(r2_score(_y[_te], _rf.predict(_X[_te])))
_manual_cv = float(np.mean(_fold_scores))
expect(evald0["cv"], _manual_cv, tol={"rel": 1e-3},
       name="cv equals an independent manual 5-fold over the same splits",
       hint="Loop KFold(5, shuffle=True, random_state=0); average per-fold r2_score.")

# Recompute the dishonest (same-data) score independently.
_rf_full = RandomForestRegressor(n_estimators=N_ESTIMATORS, random_state=0)
_rf_full.fit(_X, _y)
_recomputed_dishonest = r2_score(_y, _rf_full.predict(_X))
expect(evald0["dishonest"], _recomputed_dishonest, tol={"rel": 1e-6},
       name="dishonest equals an independent full-data fit-and-score")

# ── (c) THE TWO RELATIONSHIP INVARIANTS the exercise teaches ─────────────
# (i) DISHONEST >> HONEST by a clear margin (verified gap ~0.079 at seed 0).
expect_true(evald0["dishonest"] - evald0["honest_test"] > 0.04,
            name="same-data evaluation overstates field performance by a wide margin",
            hint="The same-data R2 sits well above the held-out test R2.")
# (ii) THE TWO HONEST ESTIMATES AGREE (verified |0.9099 - 0.9115| ~ 0.0016).
expect(evald0["honest_test"], evald0["cv"], tol={"abs": 0.03},
       name="held-out test and cross-val tell the same honest story",
       hint="Two independent honest protocols should land within a few hundredths.")

# Sanity: all three are real R2 magnitudes in [0, 1], not a degenerate constant.
expect_true(0.5 < evald0["honest_test"] < 1.0 and 0.5 < evald0["cv"] < 1.0
            and 0.9 < evald0["dishonest"] <= 1.0,
            name="all three scores are plausible R2 values")

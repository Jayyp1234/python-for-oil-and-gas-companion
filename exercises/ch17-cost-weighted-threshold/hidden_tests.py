import numpy as np

# ── Fresh inputs the visible tests never used: a SECOND forest on a new ──
# data seed. A "return 0.06" or "return 22250000" cannot survive this, because
# these probabilities come from a different dataset and a different model.
_rock2 = make_facies_dataset(seed=23)
_X2 = _rock2[["GR", "RHOB", "NPHI", "RT"]].values
_y2 = _rock2["facies"].values
from sklearn.model_selection import train_test_split as _tts
from sklearn.ensemble import RandomForestClassifier as _RFC
_X2_tr, _X2_te, _y2_tr, _y2_te = _tts(
    _X2, _y2, test_size=0.25, random_state=0, stratify=_y2)
_forest2 = _RFC(n_estimators=200, random_state=0).fit(_X2_tr, _y2_tr)
gp2 = _forest2.predict_proba(_X2_te)[:, 2]
ig2 = (_y2_te == GAS)

_bt2, _bc2 = best_threshold(gp2, ig2)
expect_true(0.0 <= _bt2 <= 1.0,
            name="fresh forest: best_threshold returns a probability in [0, 1]")
expect_true(_bc2 >= 0.0,
            name="fresh forest: best_cost is non-negative dollars")

# ── Independent recompute of cost() a second way (no student masks) ──────
# For two thresholds, recompute the dollar cost from scratch and compare.
for _t in (0.15, 0.45):
    _missed = int(np.sum(ig2 & (gp2 < _t)))
    _fa = int(np.sum(~ig2 & (gp2 >= _t)))
    expect(cost(_t, gp2, ig2), 2_000_000 * _missed + 50_000 * _fa, tol={"abs": 1.0},
           name=f"cost(t={_t}) matches an independent from-scratch recompute",
           hint="cost = $2M * (true gas not flagged) + $50k * (flagged but not gas).")

# ── Relationship invariants the exercise teaches ────────────────────────
# (i) The returned best_cost is genuinely cost(best_t, ...), not a stray number.
expect(_bc2, cost(_bt2, gp2, ig2), tol={"abs": 1.0},
       name="best_cost equals cost(best_t, ...) -- self-consistent optimum")

# (ii) It is a TRUE minimum: no worse than the default AND no worse than a near-1
#      threshold (which would miss almost all the gas).
expect_true(_bc2 <= cost(0.5, gp2, ig2),
            name="best_cost is no worse than the default 0.5")
expect_true(_bc2 <= cost(0.95, gp2, ig2),
            name="best_cost is no worse than a near-1 threshold")

# (iii) Asymmetry monotonicity: with COST_MISS >> COST_FALSE_ALARM the optimum
#       must sit strictly below 0.5 (lean toward recall).
expect_true(best_threshold(gp2, ig2)[0] < 0.5,
            name="fresh forest: asymmetric costs push best_t below 0.5")

# (iv) cost() actually uses BOTH error types: a near-1 threshold misses almost
#      all gas at $2M each, so it must cost MORE than the default 0.5.
expect_true(cost(0.99, gp2, ig2) > cost(0.5, gp2, ig2),
            name="near-1 threshold costs more than 0.5 (missed pay dominates)",
            hint="At 0.99 almost no foot is flagged, so nearly all gas is missed at $2M.")

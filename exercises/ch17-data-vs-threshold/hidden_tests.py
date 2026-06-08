import numpy as np


# ── (a) FRESH world: a brand-new dataset seed + a different subset seed ───
# Re-derive every recall on a world the visible tests never touched. A solution
# that hardcodes 0.56 / 0.72 / 0.44 cannot survive this.
_rock2 = make_facies_dataset(seed=31)
_X2 = _rock2[['GR', 'RHOB', 'NPHI', 'RT']].values
_y2 = _rock2['facies'].values
_X2tr, _X2te, _y2tr, _y2te = train_test_split(
    _X2, _y2, test_size=0.25, random_state=0, stratify=_y2)

_rng2 = np.random.default_rng(7)            # DIFFERENT subset seed than SUBSET_SEED=42
_idx2 = _rng2.choice(len(_X2tr), size=len(_X2tr) // 4, replace=False)
_X2q, _y2q = _X2tr[_idx2], _y2tr[_idx2]

_ff2 = fit_forest(_X2tr, _y2tr)
_fq2 = fit_forest(_X2q, _y2q)

_r2_full_def = gas_recall(_ff2, _X2te, _y2te, DEFAULT_THR)
_r2_q_def = gas_recall(_fq2, _X2te, _y2te, DEFAULT_THR)
_r2_full_low = gas_recall(_ff2, _X2te, _y2te, LOW_THR)
_threshold_lift2 = _r2_full_low - _r2_full_def
_data_lift2 = _r2_full_def - _r2_q_def

expect_true(0.0 <= _r2_full_def <= 1.0 and 0.0 <= _r2_full_low <= 1.0,
            name="fresh world: recalls are valid probabilities in [0, 1]")
expect_true(_r2_full_low >= _r2_full_def - 1e-9,
            name="fresh world: lowering the threshold does not lower recall")

# ── (b) INDEPENDENT recompute of gas_recall without the student's mask ────
# Recompute the gas recall a second way and demand the helper match it exactly.
_pr = _ff2.predict_proba(_X2te)[:, 2]
_ref = float(np.mean(_pr[_y2te == 2] >= DEFAULT_THR))
expect(gas_recall(_ff2, _X2te, _y2te, DEFAULT_THR), _ref, tol={"abs": 1e-9},
       name="gas_recall matches a from-scratch recall on fresh data",
       hint="recall = mean of (gas-class probability >= threshold) over true gas feet.")

# ── (c) RELATIONSHIP invariants -- the whole point of the exercise ───────

# (i) On both worlds, the free knob (threshold) lifts recall at least as much as
#     4x more training data does. Framed with slack as >= because some subset
#     draws tie. SUBSET_SEED=42 gives a clean +0.04 margin on the graded path.
expect_true(_threshold_lift2 + 1e-9 >= _data_lift2,
            name="fresh world: a lower threshold beats (or ties) 4x more data")
expect_true(threshold_lift >= data_lift,
            name="better calibration beats 4x more data for the rare class",
            hint="The cheap knob (threshold) moves recall further than the data does.")

# (ii) Monotone in threshold: lower bar -> at least as much recall. Recompute on
#      the ORIGINAL forest at three cuts and demand non-increasing recall.
_r_02 = gas_recall(forest_full, X_test, y_test, 0.2)
_r_05 = gas_recall(forest_full, X_test, y_test, 0.5)
_r_08 = gas_recall(forest_full, X_test, y_test, 0.8)
expect_true(_r_02 >= _r_05 >= _r_08,
            name="recall is non-increasing as the threshold rises (0.2 >= 0.5 >= 0.8)",
            hint="Raising the bar can only drop feet, never add them.")

# (iii) More data helps weakly on the graded path: at the same threshold the full
#       forest is no worse than the quarter forest (SUBSET_SEED=42 is pinned).
expect_true(recall_full_default >= recall_quarter_default - 1e-9,
            name="full data is no worse than a quarter at the same threshold",
            hint="With SUBSET_SEED=42 the full forest catches at least as much gas.")

# ── (d) gas_recall on the original forest matches an independent recompute ─
_pr_orig = forest_full.predict_proba(X_test)[:, 2]
_ref_orig = float(np.mean(_pr_orig[y_test == 2] >= 0.5))
expect(gas_recall(forest_full, X_test, y_test, 0.5), _ref_orig, tol={"abs": 1e-9},
       name="gas_recall matches a from-scratch recall on the original test set")

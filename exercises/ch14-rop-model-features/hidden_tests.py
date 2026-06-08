import numpy as np
import pandas as pd


# ── (a) FRESH-INPUT recompute: engineer the columns WITHOUT the student fn ─
# Build a small DataFrame the visible tests never used, compute each engineered
# column by hand, and compare element-wise. A "return hardcoded frame" cannot
# pass this -- the feature math is the deterministic anti-hardcode anchor.
_fresh = pd.DataFrame({
    "Depth (ft)": [1000.0, 2500.0, 5000.0, 7500.0, 9000.0],
    "ROP (ft/hr)": [80.0, 50.0, 30.0, 20.0, 15.0],
    "WOB (klbf)": [12.0, 20.0, 28.0, 36.0, 40.0],
    "RPM": [150, 130, 120, 100, 95],
    "Torque (ft-lbs)": [1500.0, 3000.0, 5500.0, 9000.0, 12000.0],
    "SPP (psi)": [2150, 2375, 2750, 3125, 3350],
})
_out = add_domain_features(_fresh)

_exp_td = _fresh["Torque (ft-lbs)"].values / _fresh["Depth (ft)"].values
_exp_wr = _fresh["WOB (klbf)"].values * _fresh["RPM"].values
_exp_tw = _fresh["Torque (ft-lbs)"].values / (_fresh["WOB (klbf)"].values * 1000.0)

expect_true(np.allclose(_out["Torque/Depth"].values, _exp_td, rtol=1e-6),
            name="fresh input: Torque/Depth matches a hand recompute",
            hint="Torque/Depth = Torque (ft-lbs) / Depth (ft), element-wise.")
expect_true(np.allclose(_out["WOB*RPM"].values, _exp_wr, rtol=1e-6),
            name="fresh input: WOB*RPM matches a hand recompute")
expect_true(np.allclose(_out["Torque/WOB"].values, _exp_tw, rtol=1e-6),
            name="fresh input: Torque/WOB matches a hand recompute (WOB in lbf)")

# ── (c) No mutation + shape: returns a COPY with strictly MORE columns ───
_before_cols = set(_fresh.columns)
expect_true("Torque/Depth" not in _before_cols and "Torque/Depth" in _out.columns,
            name="add_domain_features returns a COPY -- caller is not mutated")
expect_true(len(_out.columns) == len(_fresh.columns) + 3,
            name="engineered frame has exactly 3 more columns than its input")
# drilling_data, the real well, must also be untouched by the solution's call.
expect_true("Torque/Depth" not in drilling_data.columns,
            name="the original drilling_data was not mutated",
            hint="Use df.copy() inside add_domain_features.")

# ── Feature-list shape + (d) leakage guard ──────────────────────────────
expect_true(len(AUG_FEATURES) == len(BASE_FEATURES) + 3,
            name="AUG_FEATURES = BASE_FEATURES + 3 engineered columns")
expect_true("ROP (ft/hr)" not in AUG_FEATURES,
            name="leakage guard: the target ROP is not in the feature list")
expect_true(all(f in BASE_FEATURES for f in
                ["WOB (klbf)", "RPM", "Torque (ft-lbs)", "SPP (psi)", "Depth (ft)"]),
            name="BASE_FEATURES are the five raw channels")

# ── (b) DETERMINISM: same random_state => bit-identical metrics ──────────
# Proves the model is properly seeded (random_state=42), not luck-of-the-draw.
_a = train_rop_model(df_feat, AUG_FEATURES)
_b = train_rop_model(df_feat, AUG_FEATURES)
expect(_a["test_r2"], _b["test_r2"], tol={"abs": 1e-9},
       name="train_rop_model is deterministic: identical R2 on repeat",
       hint="Pass random_state through to GradientBoostingRegressor.")
expect(_a["test_mae"], _b["test_mae"], tol={"abs": 1e-9},
       name="train_rop_model is deterministic: identical MAE on repeat")
# Re-evaluating the SAME augmented config reproduces the graded r2_aug exactly.
expect(_a["test_r2"], r2_aug, tol={"abs": 1e-9},
       name="repeat run reproduces the graded r2_aug (seeded run)")

# ── Independent metric recompute on a FRESH split, no train_rop_model ────
# Refit the same estimator at a DIFFERENT split depth with a from-scratch
# scoring path and confirm train_rop_model agrees. A faked metric cannot.
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import r2_score, mean_absolute_error

def _independent_metrics(df, features, split_depth):
    tr = (df["Depth (ft)"] < split_depth).values
    te = (df["Depth (ft)"] >= split_depth).values
    X = df[features].values
    y = df[TARGET].values
    m = GradientBoostingRegressor(n_estimators=200, max_depth=5,
                                  learning_rate=0.1, random_state=42)
    m.fit(X[tr], y[tr])
    p = m.predict(X[te])
    return float(r2_score(y[te], p)), float(mean_absolute_error(y[te], p))

_ref_r2, _ref_mae = _independent_metrics(df_feat, AUG_FEATURES, 6500)
_stu = train_rop_model(df_feat, AUG_FEATURES, split_depth=6500)
expect(_stu["test_r2"], _ref_r2, tol={"abs": 1e-6},
       name="fresh split (6500 ft): R2 matches an independent refit",
       hint="train_rop_model must honor the split_depth argument, not a hardcode.")
expect(_stu["test_mae"], _ref_mae, tol={"abs": 1e-6},
       name="fresh split (6500 ft): MAE matches an independent refit")

# ── Relationship: domain features improve the held-out extrapolation ────
expect_true(r2_aug > r2_base,
            name="augmented R2 strictly beats base R2 (features add signal)",
            hint="Depth-normalized torque helps the tree extrapolate deeper.")
expect_true(result_aug["test_mae"] < result_base["test_mae"],
            name="augmented MAE strictly beats base MAE")

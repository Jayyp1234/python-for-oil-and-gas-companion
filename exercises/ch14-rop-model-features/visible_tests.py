import numpy as np

# ── The two functions exist and the engineered frame has the right columns ─
expect_true(callable(add_domain_features), name="add_domain_features is a function")
expect_true(callable(train_rop_model), name="train_rop_model is a function")
expect_true(
    all(c in df_feat.columns for c in ["Torque/Depth", "WOB*RPM", "Torque/WOB"]),
    name="df_feat has the three engineered columns",
    hint="Add 'Torque/Depth', 'WOB*RPM', and 'Torque/WOB' to a COPY of df.",
)

# ── Leakage guard: ROP must NOT be a model feature ──────────────────────
expect_true(
    "ROP (ft/hr)" not in AUG_FEATURES,
    name="ROP (the target) is never used as a feature -- no leakage",
    hint="AUG_FEATURES = BASE_FEATURES + the 3 engineered columns; ROP stays out.",
)
expect_true(
    "MSE (psi)" not in AUG_FEATURES,
    name="ROP-derived MSE is not a feature (compute_mse is demo-only)",
)

# ── Feature-engineering anchors (deterministic, exact) ──────────────────
# Row 0 of the seeded well: Torque=1482, Depth=504.1, WOB=14.2, RPM=143.
expect(float(df_feat["Torque/Depth"].iloc[0]), 1482.0 / 504.1, tol={"rel": 1e-6},
       name="Torque/Depth[0] = Torque / Depth",
       hint="out['Torque/Depth'] = out['Torque (ft-lbs)'] / out['Depth (ft)'].")
expect(float(df_feat["WOB*RPM"].iloc[0]), 14.2 * 143.0, tol={"rel": 1e-6},
       name="WOB*RPM[0] = WOB (klbf) * RPM")
expect(float(df_feat["Torque/WOB"].iloc[0]), 1482.0 / (14.2 * 1000.0), tol={"rel": 1e-6},
       name="Torque/WOB[0] = Torque / (WOB_klbf * 1000)",
       hint="Convert WOB klbf -> lbf with *1000, matching the compute_mse convention.")

# ── Model metrics: anchor loosely (sklearn versions differ under Pyodide) ─
# The depth-based split tests on an UNSEEN deeper formation, so R2 is negative
# by design -- the win is relative, not absolute.
expect(r2_base, -7.3897, tol={"abs": 0.5},
       name="base-model test R2 ~ -7.39 (extrapolation into unseen rock)",
       hint="Train on Depth < 7000, test on Depth >= 7000; R2 comes out negative.")
expect(r2_aug, -5.6084, tol={"abs": 0.5},
       name="augmented-model test R2 ~ -5.61",
       hint="Same split, BASE_FEATURES + the 3 engineered columns.")

# ── The engineered features must NOT hurt the model ─────────────────────
expect_true(r2_aug >= r2_base - 1e-9,
            name="augmented R2 is no worse than base R2 (domain features help)")
expect_true(result_aug["test_mae"] < result_base["test_mae"] + 1e-9,
            name="augmented MAE is no worse than base MAE")
expect_true(result_aug["test_mae"] > 0.0,
            name="test MAE is a positive error in ft/hr")

import numpy as np

# ── Both functions exist ─────────────────────────────────────────────────
expect_true(callable(add_engineered_features) and callable(bakeoff),
            name="add_engineered_features and bakeoff are functions")

# ── The engineered frame carries exactly the four new columns ────────────
_eng = add_engineered_features(make_log_dataset())
expect_true(set(ENG_COLS).issubset(set(_eng.columns)),
            name="engineered df has DPHI, logRT, N_D_sep, RHOB_NPHI",
            hint="Add a COPY of df with the four engineered columns.")

# ── Magnitude anchors from the verified seed-42 run ──────────────────────
expect(lin_raw_r2, 0.9151, tol={"abs": 0.01},
       name="raw linear CV R2 ~0.915",
       hint="lin_raw scores make_pipeline(StandardScaler(),LinearRegression()) on RAW_COLS.")
expect(lin_aug_r2, 0.9229, tol={"abs": 0.01},
       name="engineered linear CV R2 ~0.923",
       hint="lin_aug scores the same linear pipeline on RAW_COLS + ENG_COLS.")
expect(rf_raw_r2, 0.9115, tol={"abs": 0.012},
       name="raw forest CV R2 ~0.911",
       hint="rf_raw scores RandomForestRegressor(n_estimators=150, random_state=0) on RAW_COLS.")
expect(rf_aug_r2, 0.9128, tol={"abs": 0.012},
       name="engineered forest CV R2 ~0.913",
       hint="rf_aug scores the same forest on RAW_COLS + ENG_COLS.")

# ── The lesson, stated once: engineering lifts the linear model ──────────
expect_true(lin_aug_r2 > lin_raw_r2,
            name="engineering helps the linear model",
            hint="The RHOB*NPHI interaction product gives the linear model signal it cannot form alone.")

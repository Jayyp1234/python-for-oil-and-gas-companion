import numpy as np

# predict_sw exists and is callable.
expect_true(callable(predict_sw), name="predict_sw is a function")

# ── Magnitude anchors from the verified seed-42 run ──────────────────────
expect(sw_test_r2, 0.9237, tol={"abs": 0.02},
       name="RF predicts Sw with R2 ~ 0.92",
       hint="strong but below porosity because Sw is the noisier target")

expect(sw_rmse, 0.0656, tol={"abs": 0.01},
       name="Sw RMSE ~ 0.066 saturation units",
       hint="rmse = mean_squared_error(y_test, pred) ** 0.5")

# ── Archie says resistivity is the top predictor of saturation ───────────
expect(sw_top_feature, "RT",
       name="resistivity is the top predictor (Archie ties Rt to Sw)",
       hint="top_feature = FEATURE_COLS[argmax(rf.feature_importances_)]")

# ── R2 lands in the valid range for a useful regressor ───────────────────
expect_true(0.0 < sw_test_r2 < 1.0,
            name="R2 in the valid (0, 1) range",
            hint="A useful model explains most, but not all, of the variance.")

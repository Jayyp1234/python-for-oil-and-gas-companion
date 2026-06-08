import numpy as np

# predicted_pb returns one Standing Pb per Rs, and Pb rises with Rs.
_pred = predicted_pb(rs_scf_stb, gamma_g, T_F, API)
expect(len(_pred), 4, name="predicted_pb returns one Pb per Rs")
expect_true(np.all(np.diff(_pred) > 0),
            name="predicted Pb rises monotonically with Rs",
            hint="More dissolved gas means a higher bubble point.")

# Anchor: Standing Pb at Rs=200 for this 30-API crude.
expect(float(_pred[0]), 1178.52, tol={"abs": 0.5},
       name="Standing Pb at Rs=200 (psia)")

# The tuning factor is a sensible multiplicative correction.
expect_true(0.8 <= C <= 1.5,
            name="tuning factor C lands in a sensible band (0.8..1.5)")

# The headline result: applying C tightens the fit.
expect_true(mae_corrected < mae_uncorrected,
            name="tuned model beats raw Standing (lower MAE)",
            hint="C * predicted should sit closer to the lab data.")

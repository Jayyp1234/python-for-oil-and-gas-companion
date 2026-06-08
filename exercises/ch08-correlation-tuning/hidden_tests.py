import numpy as np


# ── Independent definitional recompute (do NOT call the user's helpers) ──
def _standing_ref(Rs, gamma_g, T_F, API):
    exponent = 0.00091 * T_F - 0.0125 * API
    return 18.2 * ((Rs / gamma_g) ** 0.83 * 10 ** exponent - 1.4)


_pred_ref = np.array([_standing_ref(r, gamma_g, T_F, API) for r in rs_scf_stb])
_C_ref = float(np.mean(pb_measured / _pred_ref))
_mae_unc_ref = float(np.mean(np.abs(pb_measured - _pred_ref)))
_mae_cor_ref = float(np.mean(np.abs(pb_measured - _C_ref * _pred_ref)))

# Stored results must match the independent recompute (defeats hardcoding).
expect(predicted, _pred_ref, tol={"abs": 1e-6},
       name="predicted array matches independent Standing recompute")
expect(C, _C_ref, tol={"abs": 1e-6},
       name="C matches independent mean-ratio recompute")
expect(mae_uncorrected, _mae_unc_ref, tol={"abs": 1e-6},
       name="mae_uncorrected matches independent recompute")
expect(mae_corrected, _mae_cor_ref, tol={"abs": 1e-6},
       name="mae_corrected matches independent recompute")

# Anchor: on this lab crude C is ~1.121 and the error drops by more than half.
expect(C, 1.120972767, tol={"abs": 1e-4},
       name="tuning factor C for the OML 58 lab crude")
expect_true(mae_corrected < 0.6 * mae_uncorrected,
            name="tuning cuts the MAE by more than 40%")

# ── tuning_factor on FRESH synthetic lab data with a known true factor ───
# Build measured = 1.30 * Standing exactly; the mean-ratio C must recover 1.30.
_rs_fresh = np.array([150.0, 350.0, 700.0])
_pred_fresh = np.array([_standing_ref(r, 0.80, 180.0, 35.0) for r in _rs_fresh])
_meas_fresh = 1.30 * _pred_fresh
_C_fresh = tuning_factor(_rs_fresh, _meas_fresh, 0.80, 180.0, 35.0)
expect(_C_fresh, 1.30, tol={"abs": 1e-6},
       name="tuning_factor recovers an exact multiplicative scale")

# predicted_pb on a fresh single-element list matches the bare correlation.
_one = predicted_pb([550.0], 0.75, 185.0, 32.0)
expect(float(_one[0]), _standing_ref(550.0, 0.75, 185.0, 32.0),
       tol={"abs": 1e-6}, name="predicted_pb agrees with standing_bubble_point")

# ── mean_abs_error closed-form on a clean fresh input ────────────────────
# |[100,200] - [130,170]| = [30,30] -> mean 30.0
_mae_known = mean_abs_error(np.array([100.0, 200.0]), np.array([130.0, 170.0]))
expect(_mae_known, 30.0, tol={"abs": 1e-9},
       name="mean_abs_error matches closed-form value")

# A perfect model has zero error.
expect(mean_abs_error(pb_measured, pb_measured), 0.0, tol={"abs": 1e-9},
       name="mean_abs_error is zero for an exact match")

# ── Physical / structural relationships ──────────────────────────────────
# Standing Pb falls with higher API (lighter oil holds less gas at a given Pb).
_low_api = predicted_pb(rs_scf_stb, gamma_g, T_F, 30.0)
_high_api = predicted_pb(rs_scf_stb, gamma_g, T_F, 40.0)
expect_true(np.all(_high_api < _low_api),
            name="higher API lowers Standing Pb at fixed Rs",
            hint="The 10**(-0.0125*API) term shrinks Pb as API rises.")

# Standing Pb rises with temperature at fixed Rs.
_cool = predicted_pb(rs_scf_stb, gamma_g, 150.0, API)
_warm = predicted_pb(rs_scf_stb, gamma_g, 220.0, API)
expect_true(np.all(_warm > _cool),
            name="higher temperature raises Standing Pb at fixed Rs")

# Scaling by the recovered C is exactly the corrected MAE the user stored.
expect(mae_corrected, mean_abs_error(pb_measured, C * predicted),
       tol={"abs": 1e-9},
       name="mae_corrected is consistent with C * predicted")

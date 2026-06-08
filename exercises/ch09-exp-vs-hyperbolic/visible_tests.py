import numpy as np

# The four functions exist.
expect_true(callable(fit_exponential), name="fit_exponential is a function")
expect_true(callable(fit_hyperbolic), name="fit_hyperbolic is a function")
expect_true(callable(rmse), name="rmse is a function")
expect_true(callable(compare), name="compare is a function")

# rmse on a perfect match is exactly zero; on a known offset it is that offset.
expect(rmse(np.array([10.0, 20.0, 30.0]), np.array([10.0, 20.0, 30.0])), 0.0,
       tol={"abs": 1e-12}, name="rmse of identical vectors is 0")
expect(rmse(np.array([10.0, 20.0]), np.array([14.0, 24.0])), 4.0,
       tol={"abs": 1e-9}, name="rmse([4,4]) = sqrt((16+16)/2) = 4.0")

# Exponential fit of OD-001 recovers qi ≈ 1780 bopd and a sensible Di.
_qi_e, _di_e = fit_exponential(T, np.asarray(Q12, dtype=float))
expect(_qi_e, 1780.0, tol={"rel": 0.05}, name="fitted exponential qi_bopd ≈ 1780")
expect_true(0.0 < _di_e < 0.5,
            name="fitted exponential di_per_month is a sane monthly decline")

# Hyperbolic fit: qi ≈ 1799 bopd and b strictly inside (0, 1).
_qi_h, _di_h, _b = fit_hyperbolic(T, np.asarray(Q12, dtype=float))
expect(_qi_h, 1800.0, tol={"rel": 0.05}, name="fitted hyperbolic qi_bopd ≈ 1800")
expect_true(0.0 < _b < 1.0, name="fitted b_factor lies in (0, 1)",
            hint="The bounds keep b inside (0,1) - a sub-harmonic conventional decline.")

# compare(...) returns the four report keys.
expect_true({"rmse_exp", "rmse_hyp", "eur_exp_bbl", "eur_hyp_bbl"} <= set(result),
            name="result has rmse_exp, rmse_hyp, eur_exp_bbl, eur_hyp_bbl")

# Hyperbolic has one more free parameter, so it fits at least as well.
expect_true(result["rmse_hyp"] <= result["rmse_exp"] + 1e-9,
            name="hyperbolic RMSE <= exponential RMSE",
            hint="More free parameters can never make the least-squares fit worse.")

# Both EURs are positive, finite reserves numbers (bbl).
expect_true(result["eur_exp_bbl"] > 0.0, name="exponential EUR is positive")
expect_true(np.isfinite(result["eur_hyp_bbl"]) and result["eur_hyp_bbl"] > 0.0,
            name="hyperbolic EUR is positive and finite")

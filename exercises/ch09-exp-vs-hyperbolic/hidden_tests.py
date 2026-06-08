import numpy as np

# ── rmse defined independently, including the n>3 / array-like path ──────
_a = np.array([100.0, 90.0, 80.0, 70.0])
_b = np.array([102.0, 88.0, 83.0, 66.0])
_rmse_ref = float(np.sqrt(np.mean((_a - _b) ** 2)))
expect(rmse(_a, _b), _rmse_ref, tol={"abs": 1e-9},
       name="rmse matches an independent recompute on a 4-point vector")
expect(rmse([5.0, 5.0], [8.0, 9.0]), float(np.sqrt((9 + 16) / 2)), tol={"abs": 1e-9},
       name="rmse accepts plain lists: sqrt((9+16)/2)")

# ── Recompute the OD-001 fits independently and anchor the result dict ───
_q = np.asarray(Q12, dtype=float)
_qi_e, _di_e = fit_exponential(T, _q)
_qi_h, _di_h, _b = fit_hyperbolic(T, _q)

# Noise-free-ish smooth history: fit must recover qi near the t=0 reading.
expect(_qi_e, 1780.0, tol={"rel": 0.05}, name="exponential qi anchored near 1780")
expect(_qi_h, 1800.0, tol={"rel": 0.05}, name="hyperbolic qi anchored near 1800")
expect_true(0.0 < _b < 1.0, name="b_factor strictly inside (0,1)")

# result's RMSE values must match RMSE of the fitted models on the data -
# defeats a hardcoded dict.
_rmse_exp_ref = float(np.sqrt(np.mean((arps_exponential(T, _qi_e, _di_e) - _q) ** 2)))
_rmse_hyp_ref = float(np.sqrt(np.mean((arps_hyperbolic(T, _qi_h, _di_h, _b) - _q) ** 2)))
expect(result["rmse_exp"], _rmse_exp_ref, tol={"rel": 0.02},
       name="result['rmse_exp'] matches RMSE of the fitted exponential model")
expect(result["rmse_hyp"], _rmse_hyp_ref, tol={"rel": 0.02},
       name="result['rmse_hyp'] matches RMSE of the fitted hyperbolic model")

# result's exponential EUR must equal eur_exponential recomputed from the fit,
# converted bopd*months -> bbl via DAYS_PER_MONTH (30.44).
_eur_exp_ref = float(eur_exponential(_qi_e, _di_e, 25)) * 30.44
expect(result["eur_exp_bbl"], _eur_exp_ref, tol={"rel": 0.02},
       name="result['eur_exp_bbl'] recomputes from the fitted (qi, Di), in bbl")
_eur_hyp_ref = float(eur_hyperbolic(_qi_h, _di_h, _b, 25)) * 30.44
expect(result["eur_hyp_bbl"], _eur_hyp_ref, tol={"rel": 0.02},
       name="result['eur_hyp_bbl'] recomputes from the fitted (qi, Di, b), in bbl")

# ── Physical-relationship anchors ────────────────────────────────────────
# 1) The hyperbolic model fits this curved decline strictly better here.
expect_true(result["rmse_hyp"] <= result["rmse_exp"] + 1e-9,
            name="RMSE_hyp <= RMSE_exp (extra parameter never hurts the fit)")

# 2) A flatter late-life decline (b > 0) keeps more reserves recoverable, so
#    the hyperbolic EUR exceeds the exponential EUR on this well.
expect_true(result["eur_hyp_bbl"] > result["eur_exp_bbl"],
            name="hyperbolic EUR exceeds exponential EUR",
            hint="b > 0 flattens the tail, so more oil is recovered above q_abandon.")

# 3) Lower abandonment rate -> higher EUR (closed-form monotonicity check).
_cmp_low = compare(T, _q, q_abandon_bopd=5)
_cmp_high = compare(T, _q, q_abandon_bopd=100)
expect_true(_cmp_low["eur_exp_bbl"] > _cmp_high["eur_exp_bbl"],
            name="lower q_abandon raises exponential EUR")
expect_true(_cmp_low["eur_hyp_bbl"] > _cmp_high["eur_hyp_bbl"],
            name="lower q_abandon raises hyperbolic EUR")

# ── Fresh synthetic well: EXACT data from known hyperbolic params ────────
# Fit must recover the true params to <1% on noise-free data (anchor at 2%).
_qi_true, _di_true, _b_true = 2400.0, 0.12, 0.6
_t_syn = np.arange(18, dtype=float)
_q_syn = arps_hyperbolic(_t_syn, _qi_true, _di_true, _b_true)
_qi_f, _di_f, _b_f = fit_hyperbolic(_t_syn, _q_syn)
expect(_qi_f, _qi_true, tol={"rel": 0.02}, name="fresh well: hyperbolic qi recovered")
expect(_di_f, _di_true, tol={"rel": 0.02}, name="fresh well: hyperbolic Di recovered")
expect(_b_f, _b_true, tol={"rel": 0.02}, name="fresh well: b_factor recovered")
# RMSE against the data it was generated from is essentially zero.
expect(rmse(arps_hyperbolic(_t_syn, _qi_f, _di_f, _b_f), _q_syn), 0.0,
       tol={"abs": 1.0}, name="fresh well: hyperbolic fit RMSE ~ 0 on exact data")

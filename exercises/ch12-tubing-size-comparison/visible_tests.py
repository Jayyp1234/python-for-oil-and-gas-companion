import numpy as np

# ── The wrapper and the underlying VLP both exist and are callable ───────
expect_true(callable(tpr_for_size) and callable(tubing_performance),
            name="tpr_for_size and tubing_performance are functions")
expect_true(callable(beggs_brill_gradient),
            name="the verified Beggs-Brill gradient is present")

# ── Shape: one BHP per rate in RATES ─────────────────────────────────────
expect_true(len(tpr_curves[2.441]) == 3,
            name="each TPR curve has one BHP per rate (3 rates)",
            hint="tpr_for_size returns a np.array the same length as `rates`.")

# ── Magnitude anchors (iterative marcher -> generous tol) ────────────────
# Smallest 1.995" tubing at 2000 STB/d already needs a lot of BHP.
expect(pwf_small_2000, 3659.9, tol={"abs": 25.0},
       name="1.995\" tubing needs ~3660 psi BHP at 2000 STB/d",
       hint="pwf_small_2000 = float(tpr_curves[1.995][1]).")
# Largest 3.958" tubing at the same rate needs much less -- friction is lower.
expect(pwf_large_2000, 2749.1, tol={"abs": 25.0},
       name="3.958\" tubing needs ~2749 psi BHP at 2000 STB/d",
       hint="pwf_large_2000 = float(tpr_curves[3.958][1]).")
# Push the small string to 4000 STB/d and friction blows the BHP up.
expect(pwf_small_4000, 5103.9, tol={"abs": 40.0},
       name="1.995\" tubing needs ~5104 psi BHP at 4000 STB/d",
       hint="pwf_small_4000 = float(tpr_curves[1.995][2]).")

# ── Physical ranges / orderings the exercise is built to teach ──────────
expect_true(2000 < pwf_small_2000 < 5000,
            name="required BHP is field-realistic")
expect_true(pwf_small_2000 > pwf_large_2000,
            name="smaller tubing needs more BHP at a high rate -> friction",
            hint="At 2000 STB/d friction (~v^2/d^5) already favours the wide pipe.")

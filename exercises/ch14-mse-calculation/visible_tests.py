import numpy as np

# ── Single-point exact-formula anchor (strongest magnitude check) ────────
# T=3000 ft-lbs, RPM=120, WOB=25 klbf, ROP=40 ft/hr, Db=8.5 in.
# rotary term = 480*3000*120 / (8.5^2 * 40)        ~ 59792.39 psi
# wob term    = 4*(25*1000) / (pi * 8.5^2)         ~   440.57 psi
# total                                             ~ 60232.95 psi
expect(float(mse_profile([3000], [120], [25.0], [40.0])[0]), 60232.95,
       tol={"rel": 1e-4},
       name="MSE at T=3000, RPM=120, WOB=25 klbf, ROP=40, Db=8.5",
       hint="rotary 480*T*RPM/(Db^2*ROP) ~ 59792.4 + wob 4*WOB_lbf/(pi*Db^2) ~ 440.6.")

# ── Whole-well aggregate magnitude ───────────────────────────────────────
expect(mse_mean, 144552.27, tol={"rel": 1e-3},
       name="mean MSE over the 300-cell well ~ 144,552 psi",
       hint="mse_mean = float(np.mean(mse_profile(...))); did you convert klbf->lbf?")

# ── Shape and sign sanity ────────────────────────────────────────────────
expect_true(np.asarray(mse_arr).shape == (len(well),),
            name="mse_arr has one MSE value per well cell",
            hint="mse_profile must return an array the same length as the well.")
expect_true(bool(np.all(np.asarray(mse_arr) > 0)),
            name="every MSE value is positive (energy per unit rock volume)")

# ── Inefficiency mask is boolean, with the expected fraction flagged ─────
expect_true(np.asarray(inefficient_mask).dtype == bool,
            name="inefficient_mask is a boolean array",
            hint="Return mse_arr > factor*ccs_arr; a comparison yields bools.")
expect(inefficient_pct, 91.67, tol={"abs": 0.5},
       name="~91.7% of cells exceed 3x rock strength (MSE >> CCS here)",
       hint="inefficient_pct = float(inefficient_mask.mean() * 100).")

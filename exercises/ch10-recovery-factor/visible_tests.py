# recovery_factor and estimate_ooip are functions.
expect_true(callable(recovery_factor), name="recovery_factor is a function")
expect_true(callable(estimate_ooip), name="estimate_ooip is a function")

# The Havlena-Odeh fit recovers ~50 million STB of oil in place.
expect(ooip_stb, 50_000_000.0, tol={"rel": 0.01},
       name="OOIP ≈ 50,000,000 STB (Havlena-Odeh slope)",
       hint="Fit F vs (Eo + Efw) through the origin, skipping the t=0 point.")

# Np carried in is the last (cumulative-to-date) entry of the survey.
expect(np_last_stb, 954191.0, tol={"abs": 1e-6},
       name="np_last_stb is the latest cumulative Np (954,191 STB)")

# RF is exactly Np_last / OOIP.
expect(rf_now, np_last_stb / ooip_stb, tol={"rel": 1e-6},
       name="rf_now = np_last_stb / ooip_stb")

# Early-life depletion: under 2% recovered so far.
expect(rf_now, 0.019, tol={"abs": 0.002},
       name="RF ≈ 0.019 (about 1.9% recovered)",
       hint="954,191 / 50,000,000 ≈ 0.0191.")
expect_true(0.0 < rf_now < 0.05,
            name="RF is small (0 < RF < 0.05) - barely into the reservoir's life")

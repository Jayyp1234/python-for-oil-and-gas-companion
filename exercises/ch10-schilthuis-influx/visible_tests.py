import numpy as np

# The two functions exist.
expect(callable(cumulative_we), True, name="cumulative_we is a function")
expect(callable(ooip_with_influx), True, name="ooip_with_influx is a function")

# We starts at zero (no drawdown at the initial pressure Pi).
expect(float(we_rb[0]), 0.0, tol={"abs": 1e-6},
       name="We[0] = 0 at Pi (zero drawdown)",
       hint="At Pi the pressure drop is zero, so the cumulative influx is zero.")

# We is monotonically increasing - every later drawdown adds more water.
expect_true(bool(np.all(np.diff(np.asarray(we_rb, float)) > 0.0)),
            name="We increases at every step",
            hint="Each year the drawdown (Pi - P) is positive and growing, so "
                 "the running sum keeps climbing.")

# Final-year cumulative influx: k * sum of all annual drawdowns.
expect(float(we_rb[-1]), 150.0 * float(np.sum(4000.0 - P_psi)) * 1.0,
       tol={"rel": 0.01},
       name="We[-1] = k * Σ(Pi - P) * dt = 450,000 RB")

# No-influx OOIP - the closed-tank reading is about 50 MMSTB.
expect(float(ooip_no_influx_stb), 50_000_000.0, tol={"rel": 0.01},
       name="OOIP without influx ≈ 50.0 MMSTB",
       hint="Slope of F vs (Eo + Efw) through the origin, skipping t=0.")

# Influx-corrected OOIP - subtracting We pulls the honest OOIP down to ~34.9 MMSTB.
expect(float(ooip_with_influx_stb), 34_906_935.0, tol={"rel": 0.01},
       name="OOIP with influx ≈ 34.9 MMSTB")

# The headline lesson: aquifer support inflates the apparent OOIP.
expect_true(ooip_with_influx_stb < ooip_no_influx_stb,
            name="accounting for We LOWERS the OOIP estimate",
            hint="Removing positive We from F flattens the Havlena-Odeh line, "
                 "so the slope (OOIP) shrinks.")

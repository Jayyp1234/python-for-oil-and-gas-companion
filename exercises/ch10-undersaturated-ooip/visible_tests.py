# result is the (ooip_stb, r2) tuple from estimate_ooip on the D-Block arrays.
expect_true(isinstance(result, (tuple, list)) and len(result) == 2,
            name="result is a 2-tuple (ooip_stb, r2)")

ooip_stb, r2 = result

# Headline answer: the Havlena-Odeh slope is the 50-MMSTB OOIP.
expect(ooip_stb, 50_000_000.0, tol={"rel": 0.01},
       name="OOIP ~= 50,000,000 STB",
       hint="The slope of F vs (Eo + Efw) through the origin is N in STB.")

# A near-perfect straight line confirms pure depletion is the right model.
expect_true(r2 > 0.999,
            name="straight-line fit R^2 > 0.999",
            hint="If R^2 is poor or N is off, check that you skipped the t = 0 row.")

# Recompute F and (Eo + Efw) so we can sanity-check the physics the learner used.
F, Eo, Eg, Efw, Rp, dP = calculate_mbe_terms(
    P_psi, Np_stb, Gp_scf, Wp_stb, Bo, Bg, Rs, Bw, Boi, Bgi, Rsi, Swi, cw, cf, Pi
)
_x = Eo + Efw

# Above the bubble point the oil EXPANDS as P drops, so (Eo + Efw) > 0 and rises.
# A NEGATIVE value here means the Bo trend is upside down.
expect_true(bool(np.all(_x[1:] > 0.0)),
            name="(Eo + Efw) is positive at every produced step",
            hint="Above Pb, Bo INCREASES as pressure drops, so Eo > 0.")
expect_true(bool(np.all(np.diff(_x[1:]) > 0.0)),
            name="(Eo + Efw) increases monotonically as pressure drops")

# Underground withdrawal F is positive and strictly increasing with production.
expect_true(bool(np.all(F[1:] > 0.0)),
            name="F (underground withdrawal) is positive at every produced step")
expect_true(bool(np.all(np.diff(F[1:]) > 0.0)),
            name="F increases monotonically with cumulative production")

# Above Pb the gas term cancels (Rp - Rs = 0), so F collapses to Np * Bo.
expect(F, Np_stb * Bo, tol={"abs": 1e-6},
       name="above Pb, F = Np * Bo (the gas term cancels)")

import numpy as np

# The functions exist.
expect_true(callable(build_k), name="build_k is a function")
expect_true(callable(run_hetero), name="run_hetero is a function")
expect_true(callable(dp_across), name="dp_across is a function")
expect_true(callable(harmonic_T), name="harmonic_T is a function")

# The permeability field is the right length and has the streak in the right place.
expect(len(k_field), NX, name="k_field has one value per cell (length NX)")
expect_true(np.allclose(k_field[STREAK_START:STREAK_END], K_STREAK),
            name="streak cells are K_STREAK (10 md)",
            hint="k[STREAK_START:STREAK_END] = K_STREAK")
expect_true(np.isclose(k_field[SAND_LO], K_SAND) and np.isclose(k_field[STREAK_START - 1], K_SAND),
            name="cells outside the streak stay K_SAND (200 md)")

# The run completes and returns a full pressure profile.
expect(len(p_final), NX, name="run_hetero returns one pressure per cell")
expect_true(np.all(np.isfinite(p_final)),
            name="every cell pressure is finite (the run completed)")

# Harmonic-mean kh at the sand|streak boundary barely exceeds the LOW value
# (2*200*10/210 = 19.05 md), NOT the arithmetic average: a series of flow
# resistances is dominated by its worst (lowest-k) link.
expect_true(harmonic_T(k_field, SAND_LO, SAND_LO + 1) > 10 * harmonic_T(k_field, STREAK_START - 1, STREAK_START),
            name="sand|sand transmissibility is >10x the sand|streak value",
            hint="A series of resistances is dominated by the worst (lowest-k) link.")

# THE HEADLINE: the gradient is far steeper across the streak than across an
# equal five-cell span of clean sand.
expect_true(dp_streak_psi > 10 * dp_sand_psi,
            name="streak pressure drop is >10x the sand pressure drop (localized drop)",
            hint="Low k -> low transmissibility -> the gradient must spike to pass the same flux.")

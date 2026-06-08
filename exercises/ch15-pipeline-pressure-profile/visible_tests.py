import numpy as np

# pressure_profile exists and returns two arrays of the requested length.
expect_true(callable(pressure_profile), name="pressure_profile is a function")
expect_true(x_mi is not None and len(x_mi) == N_POINTS,
            name="x_mi has N_POINTS (101) nodes",
            hint="x = np.linspace(0, L_miles, n_points).")
expect_true(p_psia is not None and len(p_psia) == N_POINTS,
            name="p_psia has N_POINTS (101) nodes")

# ── Endpoints are pinned exactly to the boundary conditions ───────────────
expect(float(p_psia[0]), 1200.0, tol={"abs": 1e-6},
       name="inlet pressure P(0) = 1200 psia",
       hint="At x=0 the formula reduces to sqrt(P1**2) = P1.")
expect(float(p_psia[-1]), 800.0, tol={"abs": 1e-6},
       name="outlet pressure P(L) = 800 psia",
       hint="At x=L the formula reduces to sqrt(P2**2) = P2.")

# ── Midpoint sits ABOVE the linear average (the non-linear payoff) ─────────
# Linear interpolation would give (1200+800)/2 = 1000; the real profile is
# convex, so the mile-50 pressure is ~1019.8 psia.
expect(p_mid, 1019.80, tol={"abs": 0.1},
       name="P at mile 50 ~ 1019.8 psia (above the 1000 linear average)",
       hint="p_mid = float(p_psia[50]); it must exceed (P1+P2)/2.")
expect_true(p_mid > (1200.0 + 800.0) / 2.0,
            name="midpoint pressure exceeds the linear average -- profile is convex")

# ── Quarter-point anchor ──────────────────────────────────────────────────
expect(p_at_25, 1113.55, tol={"abs": 0.1},
       name="P at mile 25 ~ 1113.55 psia",
       hint="p_at_25 = float(p_psia[25]).")

# ── The profile drops monotonically from inlet to outlet ─────────────────
_p = np.asarray(p_psia, dtype=float)
expect_true(np.all(np.diff(_p) < 0),
            name="pressure is strictly decreasing along the line",
            hint="Gas flows from high to low pressure, every node lower than the last.")

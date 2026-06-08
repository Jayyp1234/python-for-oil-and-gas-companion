import numpy as np

# ── Independent recompute of We at one interior step ─────────────────────
# Do NOT trust we_rb: rebuild the year-3 entry from the raw definition
# We[i] = k * Σ_{j<=i} (Pi - P[j]) * dt, so a hardcoded array cannot pass.
_i = 3
_we_i = 150.0 * float(np.sum(4000.0 - P_psi[: _i + 1])) * 1.0
expect(float(we_rb[_i]), _we_i, tol={"rel": 1e-9},
       name="We[3] matches an independent k*Σ(Pi-P)*dt recompute")

# Full-array independent recompute via the cumulative definition.
_we_ref = 150.0 * np.cumsum((4000.0 - P_psi) * 1.0)
expect(np.asarray(we_rb, float), _we_ref, tol={"abs": 1e-6},
       name="we_rb matches the full Schilthuis cumulative recompute")

# ── dt and k scale We linearly (physical anchors) ────────────────────────
# Doubling the influx constant doubles the influx at every step.
_we_2k = cumulative_we(P_psi, Pi, 300.0)
expect(np.asarray(_we_2k, float), 2.0 * _we_ref, tol={"abs": 1e-6},
       name="doubling k doubles We",
       hint="We is linear in the influx constant k.")

# Halving the time step halves the influx.
_we_halfdt = cumulative_we(P_psi, Pi, 150.0, dt=0.5)
expect(np.asarray(_we_halfdt, float), 0.5 * _we_ref, tol={"abs": 1e-6},
       name="halving dt halves We",
       hint="We is linear in the time step dt.")

# ── cumulative_we on a FRESH pressure history ────────────────────────────
# A faster blowdown from a higher datum - different numbers, same model.
_P_fresh = np.array([5000.0, 4700.0, 4400.0, 4100.0, 3800.0])
_Pi_fresh = 5000.0
_we_fresh = cumulative_we(_P_fresh, _Pi_fresh, 200.0, dt=1.0)
_we_fresh_ref = 200.0 * np.cumsum((_Pi_fresh - _P_fresh) * 1.0)
expect(np.asarray(_we_fresh, float), _we_fresh_ref, tol={"abs": 1e-6},
       name="fresh pressure history: We matches the Schilthuis recompute")
expect(float(_we_fresh[0]), 0.0, tol={"abs": 1e-6},
       name="fresh history: We[0] = 0 at its own Pi")
expect_true(bool(np.all(np.diff(np.asarray(_we_fresh, float)) > 0.0)),
            name="fresh history: We still strictly increasing")

# ── ooip_with_influx: direction and consistency anchors ──────────────────
# Independent recompute of the influx-corrected slope through the origin.
_x = (Eo + Efw)[1:]
_N_ref, _ = ooip_through_origin(_x, (F - we_rb)[1:])
expect(float(ooip_with_influx_stb), _N_ref, tol={"rel": 1e-9},
       name="ooip_with_influx matches an independent origin-regression")

# Zero influx must reproduce the closed-tank OOIP exactly.
_N_zero = ooip_with_influx(F, Eo, Efw, np.zeros_like(F))
expect(float(_N_zero), float(ooip_no_influx_stb), tol={"rel": 1e-9},
       name="ooip_with_influx(We=0) == the no-influx OOIP",
       hint="With no aquifer support the correction vanishes.")

# More influx -> smaller apparent OOIP (the masquerade is monotone).
_N_more = ooip_with_influx(F, Eo, Efw, 2.0 * we_rb)
expect_true(_N_more < ooip_with_influx_stb < ooip_no_influx_stb,
            name="larger We -> smaller OOIP (strictly decreasing)",
            hint="Each barrel of influx removed from F lowers the line's slope.")

# Physical anchor: the no-influx slope sits near 50 MMSTB, the corrected one
# is materially lower (the ~15 MMSTB 'extra' was the aquifer).
expect_true(ooip_no_influx_stb > 45_000_000.0,
            name="closed-tank OOIP near 50 MMSTB")
expect_true(ooip_with_influx_stb < 40_000_000.0,
            name="influx-corrected OOIP falls well below the closed-tank value")

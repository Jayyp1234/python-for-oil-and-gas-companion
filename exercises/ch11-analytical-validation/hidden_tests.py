import numpy as np
from scipy.special import expi


# ── Independent recompute of ei_drawdown on FRESH inputs ─────────────────
# A hardcoded number cannot pass: different r, t, q, and rock from the OD-021
# case. The producer rate is negative -> the drawdown must be negative.
def _ei_ref(r, t, q, k, phi, mu, ct, h, B):
    return -70.6 * q * B * mu / (k * h) * expi(-948.0 * phi * mu * ct * r ** 2 / (k * t))


_args = dict(r=120.0, t=60.0, q=-180.0, k=35.0, phi=0.18, mu=1.4, ct=1.3e-5, h=55.0, B=1.05)
expect(ei_drawdown(**_args), _ei_ref(**_args), tol={"rel": 1e-9},
       name="ei_drawdown matches the line-source formula on fresh inputs")
expect_true(ei_drawdown(**_args) < 0,
            name="ei_drawdown is negative for a producer (q < 0)",
            hint="expi(negative arg) is negative; -70.6*q (q<0) keeps the product negative.")
# An injector (q > 0) must give a POSITIVE pressure response (buildup).
expect_true(ei_drawdown(r=120.0, t=60.0, q=+180.0, k=35.0, phi=0.18,
                        mu=1.4, ct=1.3e-5, h=55.0, B=1.05) > 0,
            name="ei_drawdown is positive for an injector (q > 0)")


# ── Re-validate the simulator vs Ei on a DIFFERENT grid and radius ───────
# Recompute the match from scratch (nr=500, r_obs=50 ft) so a hardcoded
# sim_result cannot pass. Convert days -> hours for the Ei call.
_r2, _dp2 = simulate_drawdown(nr=500, r_obs_ft=50.0)
_ei2 = ei_drawdown(_r2, T_DAYS * 24.0, -Q_STBD, K_MD, PHI, MU_CP, CT_PSI, H_FT, BO)
expect_true(_dp2 < 0 and _ei2 < 0,
            name="fresh-grid simulated and analytical drawdowns are both negative")
expect(_dp2, _ei2, tol={"rel": 0.12},
       name="fresh grid (nr=500, r~50 ft): simulator matches Ei within 12 %",
       hint="The line-source match is grid-independent once the grid is fine and infinite-acting.")


# ── Physical-relationship anchors ────────────────────────────────────────
# 1) LINEARITY: drawdown is proportional to rate. Doubling q doubles dP at a
#    fixed radius/time (single-phase, slightly-compressible flow is linear).
res_q150 = Reservoir1D(NR, RW_FT, RE_FT, H_FT, K_MD, PHI, CT_PSI, MU_CP, PI_PSI, BO)
res_q150.add_well(0, rate_stbd=-150.0)
res_q150.run(T_DAYS, DT_DAYS)
_cell = int(np.argmin(np.abs(res_q150.r - R_OBS_FT)))
_dp_half = float(res_q150.P[_cell] - PI_PSI)
expect(dP_sim_psi / _dp_half, 2.0, tol={"rel": 0.02},
       name="drawdown is linear in rate (q=300 gives ~2x the q=150 drawdown)",
       hint="Single-phase diffusivity is linear: dP scales with q.")

# 2) MONOTONICITY: pressure is lowest at the well and recovers toward Pi
#    outward, so drawdown shrinks (becomes less negative) with radius; every
#    cell pressure is <= Pi (a producer can only lower pressure).
res = Reservoir1D(NR, RW_FT, RE_FT, H_FT, K_MD, PHI, CT_PSI, MU_CP, PI_PSI, BO)
res.add_well(0, rate_stbd=-Q_STBD)
res.run(T_DAYS, DT_DAYS)
_dd = res.P - PI_PSI
expect_true(np.all(np.diff(_dd) >= -1e-9),
            name="drawdown shrinks monotonically with radius (recovers toward Pi)",
            hint="Pressure is lowest at the producing wellbore and rises outward.")
expect_true(np.all(_dd <= 1e-9),
            name="every cell pressure is <= Pi (a producer only lowers pressure)")

# 3) INFINITE-ACTING: the outer boundary must be untouched at T_DAYS, otherwise
#    the Ei (infinite-reservoir) comparison would be invalid. Drawdown at the
#    outermost cell is essentially zero.
expect(float(_dd[-1]), 0.0, tol={"abs": 1e-3},
       name="outer boundary is undisturbed at t=3 d (reservoir is infinite-acting)",
       hint="re=20000 ft is far beyond the radius of investigation at 3 days.")

# 4) The headline agreement holds tightly: rel_err is small (the simulator is
#    validated), and would BLOW UP to ~0.16+ if days were not converted to hours.
expect_true(rel_err < 0.12,
            name="simulator-vs-Ei relative error is within tolerance",
            hint="rel_err ~0.16 means t was left in days; the 948 constant needs hours (t*24).")
expect(dP_sim_psi, dP_ei_psi, tol={"rel": 0.12},
       name="simulated and analytical drawdown agree at the mid-field point")

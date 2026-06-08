import numpy as np


# ── Independent definitional recompute (do NOT call the user's function) ──
def _pb_ref(Rs, gamma_g, T_F, API):
    exponent = 0.00091 * T_F - 0.0125 * API
    return 18.2 * ((Rs / gamma_g) ** 0.83 * 10 ** exponent - 1.4)


# Every value in the graded dict must match the closed-form recompute.
for _T in range(100, 301, 20):
    expect(float(pb_by_temp[_T]), _pb_ref(500.0, 0.78, _T, 30.0),
           tol={"abs": 1e-4},
           name=f"Pb({_T} degF) matches independent recompute")

# The keys must be the swept temperatures themselves, not 0..n indices.
expect(sorted(pb_by_temp.keys()), list(range(100, 301, 20)),
       name="dict keyed by temperature, not by index")


# ── Call the user's function with FRESH inputs (defeats a hardcoded dict) ─
# Different fluid: API=35, gg=0.70, Rs=300, odd temperature grid.
_fresh_temps = [110, 175, 245, 290]
_fresh = pb_vs_temperature(_fresh_temps, 300.0, 0.70, 35.0)
for _T in _fresh_temps:
    expect(float(_fresh[_T]), _pb_ref(300.0, 0.70, _T, 35.0),
           tol={"abs": 1e-4},
           name=f"pb_vs_temperature recomputes correctly at {_T} degF "
                f"(fresh fluid)")

# Fresh sweep is also strictly increasing in T.
expect_true(all(_fresh[_fresh_temps[i + 1]] > _fresh[_fresh_temps[i]]
                for i in range(len(_fresh_temps) - 1)),
            name="fresh-fluid Pb strictly increases with temperature")


# ── Physical anchors ──────────────────────────────────────────────────────
# 1. Monotonic rise with temperature on the graded fluid.
_t = sorted(pb_by_temp.keys())
expect_true(all(pb_by_temp[_t[i + 1]] > pb_by_temp[_t[i]]
                for i in range(len(_t) - 1)),
            name="graded Pb strictly increases across every 20degF step")

# 2. The 300->100 spread is positive and physically sized (hundreds of psi).
_spread = pb_by_temp[300] - pb_by_temp[100]
expect_true(_spread > 500.0,
            name="200degF of heating lifts Pb by >500 psia",
            hint="Pb(300) ~ 3049 psia vs Pb(100) ~ 1997 psia.")

# 3. At fixed temperature, more dissolved gas (higher Rs) raises Pb.
_pb_lo_gor = pb_vs_temperature([200], 300.0, 0.78, 30.0)[200]
_pb_hi_gor = pb_vs_temperature([200], 700.0, 0.78, 30.0)[200]
expect_true(_pb_hi_gor > _pb_lo_gor,
            name="higher Rs raises Pb at fixed T (more gas to hold down)",
            hint="Pb climbs with solution GOR in Standing's correlation.")

# 4. Closed-form spot value at 200 degF for the base fluid.
expect(float(pb_by_temp[200]), _pb_ref(500.0, 0.78, 200.0, 30.0),
       tol={"abs": 1e-4},
       name="Pb(200 degF) matches closed-form Standing value")

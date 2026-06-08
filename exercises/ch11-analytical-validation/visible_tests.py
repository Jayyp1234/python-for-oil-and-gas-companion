import numpy as np

# The two functions exist.
expect_true(callable(ei_drawdown), name="ei_drawdown is a function")
expect_true(callable(simulate_drawdown), name="simulate_drawdown is a function")

# simulate_drawdown returns (r_mid_ft, dP_sim_psi).
expect_true(isinstance(sim_result, tuple) and len(sim_result) == 2,
            name="simulate_drawdown returns a 2-tuple (r_mid_ft, dP_sim_psi)")

# The observation cell sits in the mid field (~75 ft on the log grid).
expect(r_mid_ft, 74.82, tol={"rel": 0.05},
       name="observation radius is the mid-field cell (~75 ft)")

# Both drawdowns are NEGATIVE - a producer draws pressure DOWN, not up.
expect_true(dP_sim_psi < 0,
            name="simulated drawdown is negative (a drawdown)",
            hint="A producer is add_well(0, rate_stbd=-Q_STBD); the cell pressure falls below Pi.")
expect_true(dP_ei_psi < 0,
            name="analytical (Ei) drawdown is negative",
            hint="Pass q < 0 to ei_drawdown so the result comes out negative.")

# The headline result: the simulator reproduces the line-source solution to
# well under 15 % at this early-time, mid-field point.
expect(dP_sim_psi, -37.22, tol={"rel": 0.05},
       name="simulated drawdown ~ -37.2 psi at r~75 ft, t=3 d")
expect(dP_ei_psi, -37.24, tol={"rel": 0.05},
       name="analytical drawdown ~ -37.2 psi at r~75 ft, t=3 d")
expect_true(rel_err < 0.12,
            name="simulator agrees with the Ei line-source to within 12 %",
            hint="If rel_err is ~0.16+ you likely passed t in DAYS; the 948 constant needs HOURS (t*24).")

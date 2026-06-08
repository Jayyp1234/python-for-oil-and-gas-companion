import numpy as np

# run_pair exists and returns the three pieces in order.
expect_true(callable(run_pair), name="run_pair is a function")
expect_true(p_profile is not None and len(p_profile) == NX,
            name="p_profile is the 50-cell pressure array",
            hint="Return sim.P (length NX) as the third tuple element.")

# ── Mass balance: a BALANCED pair leaves the mean pressure at Pi ─────────
# Every barrel injected at cell 0 is produced at cell NX-1, so the average
# reservoir pressure cannot drift away from the initial 4000 psi.
expect(pavg_psi, PI_PSI, tol={"abs": 1.0},
       name="mean reservoir pressure stays ~= Pi (4000 psi) -- mass balance",
       hint="With +q in and -q out, average pressure is conserved.")

# ── A real, physical gradient (hundreds of psi, NOT 1e7) develops ───────
# The injector cell rides above Pi, the producer cell sits below it.
expect(gradient_psi, 334.783, tol={"abs": 1.0},
       name="injector-to-producer gradient ~ 335 psi at q = 350 STB/d",
       hint="gradient = P_profile[0] - P_profile[-1].")
expect_true(gradient_psi > 0,
            name="gradient is positive (injector end is the high-pressure end)")
expect_true(gradient_psi < 5000.0,
            name="gradient is physical, not the old 1e7-psi bug",
            hint="A mass-conserving simulator gives O(100) psi, not O(1e7).")

# ── Profile shape: high at the injector, low at the producer ────────────
expect_true(p_profile[0] > PI_PSI > p_profile[-1],
            name="P[0] > Pi > P[-1] (pressure support upstream, drawdown downstream)")

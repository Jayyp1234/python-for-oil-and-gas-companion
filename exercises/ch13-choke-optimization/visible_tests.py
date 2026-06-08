import numpy as np

# ── optimize_choke exists and returns the two pieces in order ────────────
expect_true(callable(optimize_choke), name="optimize_choke is a function")

# ── Optimal rate is the IPR supply at the separator-floor pressure ───────
# Pulling downstream pressure to the floor (100 psi) gives the max drawdown,
# so q_opt = q_ipr(100) = 2 * (1500 - 100) = 2800 STB/d.
expect(q_opt, 2800.0, tol={"abs": 1.0},
       name="optimal rate = IPR supply at the separator-floor pressure",
       hint="q_opt = q_ipr(P_DOWN_MIN) = J_IPR * (P_RES - P_DOWN_MIN).")

# ── Optimal bean is the smallest one that passes the IPR-limited rate ────
expect(d_opt, 0.36436, tol={"abs": 0.005},
       name="optimal bean ~ 0.364 in (~23/64\") - smallest bean that passes q_opt",
       hint="brentq( q_choke(d, P_DOWN_MIN) - q_opt, 0.05, 5.0 ).")

# ── The bean is big enough: it actually passes the IPR-limited rate ─────
expect_true(q_choke(d_opt, P_DOWN_MIN) >= q_opt - 1.0,
            name="bean capacity meets the IPR-limited rate (constraint satisfied)",
            hint="q_choke(d_opt, P_DOWN_MIN) should equal q_opt to within rounding.")

# ── ...but not oversized: a 10%-smaller bean would choke the well ───────
expect_true(q_choke(d_opt * 0.9, P_DOWN_MIN) < q_opt,
            name="a smaller bean would choke the well below its IPR potential",
            hint="The optimum is the SMALLEST bean that meets the rate, not the biggest.")

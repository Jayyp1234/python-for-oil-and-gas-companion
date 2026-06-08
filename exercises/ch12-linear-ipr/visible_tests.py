import numpy as np

# linear_ipr exists and the driver produced a rate per Pwf.
expect_true(callable(linear_ipr), name="linear_ipr is a function")
expect_true(q_test is not None and len(q_test) == 3,
            name="IPR returns one rate per Pwf",
            hint="q_test = linear_ipr(PE, J, PWF_TEST) with three test pressures.")

# ── Magnitude anchors: qo = J * (Pe - Pwf) at three drawdowns ───────────
# J = 12, Pe = 3800.  qo = 12 * (3800 - Pwf).
expect(q_at_2000, 21600.0, tol={"abs": 0.5},
       name="rate at Pwf=2000 psi is 21,600 STB/day",
       hint="qo = J * (Pe - Pwf) = 12 * (3800 - 2000).")
expect(q_at_1000, 33600.0, tol={"abs": 0.5},
       name="rate at Pwf=1000 psi is 33,600 STB/day",
       hint="qo = J * (Pe - Pwf) = 12 * (3800 - 1000).")
expect(q_at_zero, 45600.0, tol={"abs": 0.5},
       name="rate at Pwf=0 psi is 45,600 STB/day",
       hint="qo = J * (Pe - Pwf) = 12 * (3800 - 0).")

# ── Absolute open flow is the Pwf=0 rate ────────────────────────────────
expect(aof, 45600.0, tol={"abs": 0.5},
       name="absolute open flow (Pwf=0) is 45,600 STB/day",
       hint="AOF = q at Pwf = 0 = J * Pe.")

# ── Direction of the IPR: rate rises as Pwf falls ───────────────────────
expect_true(q_at_zero > q_at_2000,
            name="rate rises as Pwf falls (more drawdown -> more flow)",
            hint="qo = J * (Pe - Pwf): smaller Pwf means larger (Pe - Pwf).")

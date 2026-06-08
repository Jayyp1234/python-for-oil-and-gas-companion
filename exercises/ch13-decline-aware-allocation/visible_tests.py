import numpy as np

# ── The three functions exist and the schedule has the right shape ───────
expect_true(callable(qmax_at_month), name="qmax_at_month is a function")
expect_true(callable(optimize_month), name="optimize_month is a function")
expect_true(callable(schedule), name="schedule is a function")
expect_true(len(monthly_totals) == 12,
            name="schedule returns 12 monthly totals",
            hint="One entry per decline month, m = 0..11.")

# ── Decline math: month 0 is the initial rate, later months decay ────────
expect(float(qmax_at_month(QI, DM, 0)[0]), 1500.0, tol={"abs": 1e-6},
       name="month 0 returns the initial rate qi (well 1 = 1500 STB/d)",
       hint="qmax_at_month(qi, dm, 0) = qi * exp(0) = qi.")
expect(float(qmax_at_month(QI, DM, 12)[3]), 800.0 * np.exp(-0.08 * 12),
       tol={"rel": 1e-4},
       name="well 4 deliverability after 12 months = 800*exp(-0.08*12)",
       hint="Arps exponential: qi * exp(-dm * month), element-wise.")

# ── Allocation magnitudes (real LP numbers) ─────────────────────────────
expect(total_month0, 3340.602, tol={"abs": 1.0},
       name="month-0 optimal oil ~ 3341 STB/d",
       hint="LP-constrained total at the initial well maxes.")
expect(total_month11, 2497.253, tol={"abs": 1.0},
       name="month-11 optimal oil ~ 2497 STB/d",
       hint="Same LP after 11 months of per-well decline.")

# ── Field oil declines every single month ───────────────────────────────
# Wells lose deliverability month to month; allocation can only divide a
# shrinking pie, it cannot recover lost capacity.
expect_true(bool(np.all(np.diff(np.asarray(monthly_totals)) < 0)),
            name="total oil strictly decreases every month",
            hint="Each well's max falls, so the optimal total can only drop.")

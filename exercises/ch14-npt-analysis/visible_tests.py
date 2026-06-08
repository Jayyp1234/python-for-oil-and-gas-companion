# ── Functions and output variables exist ─────────────────────────────────
expect_true(callable(categorize_time), name="categorize_time is a function")
expect_true(callable(invisible_lost_time), name="invisible_lost_time is a function")

# ── Hour buckets on the OML-58 log ───────────────────────────────────────
# Total = 92 + 14 + 22 + 8 + 48 + 10 = 194 hr; only drilling (92) is productive.
expect(time_summary['total_hours'], 194.0, tol={"abs": 1e-6},
       name="total rig hours = 194",
       hint="Sum every (activity, hours) pair in OPS_LOG.")
expect(time_summary['productive_hours'], 92.0, tol={"abs": 1e-6},
       name="productive hours = 92 (drilling only)",
       hint="Only activities in PRODUCTIVE_ACTIVITIES count as productive.")
expect(time_summary['npt_hours'], 102.0, tol={"abs": 1e-6},
       name="NPT hours = 102 (everything that is not drilling)",
       hint="npt_hours = total_hours - productive_hours.")

# ── Percentages ──────────────────────────────────────────────────────────
expect(productive_pct, 47.42, tol={"abs": 0.1},
       name="productive % ~ 47.4 of total time",
       hint="productive_hours / total_hours * 100.")
expect(npt_pct, 52.58, tol={"abs": 0.1},
       name="NPT % ~ 52.6 of total time",
       hint="npt_hours / total_hours * 100.")
expect(productive_pct + npt_pct, 100.0, tol={"abs": 1e-6},
       name="productive % + NPT % = 100 (the two buckets are exhaustive)")

# ── Invisible lost time ──────────────────────────────────────────────────
# Drilled 92 hr; a best-in-class offset needed 70 hr -> 22 hr of slow drilling
# that never appears on the NPT report.
expect(ilt_hours, 22.0, tol={"abs": 1e-6},
       name="invisible lost time = 92 - 70 = 22 hr",
       hint="ILT = actual productive hours - best_drill_hours.")

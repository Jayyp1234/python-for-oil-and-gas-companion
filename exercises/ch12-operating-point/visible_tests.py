import numpy as np

# ── The functions exist ──────────────────────────────────────────────────
expect_true(callable(operating_point) and callable(find_operating_rate),
            name="operating_point and find_operating_rate are functions")

# ── Operating-point anchors for the Exercise 12.6 well ───────────────────
# (iterative Beggs-Brill VLP + brentq root-find -> generous tolerances)
expect(q_op, 4119.9, tol={"abs": 20.0},
       name="operating rate ~ 4120 STB/day at the IPR/TPR crossing",
       hint="q_op = find_operating_rate(PE, PB, J, PWH, DEPTH, TUBING_ID).")
expect(pwf_op, 3411.4, tol={"abs": 20.0},
       name="flowing BHP ~ 3411 psi at the operating point",
       hint="Recompute Pwf at q_op from the composite inverse-IPR closed form.")
expect(drawdown_psi, 588.6, tol={"abs": 20.0},
       name="drawdown ~ 589 psi (Pe - Pwf at the operating point)")

# ── Internal consistency: drawdown is exactly Pe - Pwf ───────────────────
expect(drawdown_psi, PE - pwf_op, tol={"abs": 1.0},
       name="drawdown = Pe - Pwf",
       hint="drawdown_psi must equal PE minus pwf_op.")

# ── Physical ranges ──────────────────────────────────────────────────────
expect_true(0 < pwf_op < PE,
            name="flowing BHP between 0 and reservoir pressure",
            hint="Pwf cannot exceed Pe and cannot be negative.")
expect_true(q_op > 0,
            name="well flows naturally (positive operating rate)")

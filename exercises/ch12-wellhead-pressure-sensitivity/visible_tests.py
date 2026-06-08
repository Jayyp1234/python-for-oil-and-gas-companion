import numpy as np

# ── The two student functions exist ──────────────────────────────────────
expect_true(callable(pwh_sweep) and callable(flowing_limit),
            name="pwh_sweep and flowing_limit are functions")

# ── Shape: one operating rate per wellhead pressure ──────────────────────
expect_true(rates is not None and len(rates) == len(PWH_VALUES),
            name="rates has one entry per Pwh in PWH_VALUES",
            hint="Return a numpy array with len(pwh_values) operating rates.")

# ── Magnitude anchors on the live limb (real Beggs-Brill numbers) ────────
# The rate is ~4200 STB/d and barely changes with backpressure -- until it
# falls off a cliff. These are the operating rates at Pwh = 50 and 250 psi.
expect(rate_at_50, 4199.7, tol={"abs": 30.0},
       name="operating rate ~4200 STB/d at Pwh = 50 psi",
       hint="rate_at_50 = float(rates[0]).")
expect(rate_at_250, 4119.9, tol={"abs": 30.0},
       name="operating rate ~4120 STB/d at Pwh = 250 psi",
       hint="rate_at_250 = float(rates[4]).")

# ── Well-death detection: this well dies at Pwh = 300 psi on this grid ────
expect(kill_pwh, 300.0, tol={"abs": 1.0},
       name="well dies at Pwh = 300 psi (lowest backpressure with rate 0)",
       hint="flowing_limit = min(pwh for pwh, r in zip(...) if r <= 0.0).")
expect_true(rates[4] > 0 and rates[5] <= 0,
            name="alive at Pwh=250 (idx 4), dead at Pwh=300 (idx 5)",
            hint="The TPR stops intersecting the IPR between 250 and 300 psi.")

# ── Physical sanity: the well flows at low backpressure ──────────────────
expect_true(rate_at_50 > 0,
            name="well flows (rate > 0) at low backpressure",
            hint="Low Pwh keeps the operating point on the IPR/TPR crossing.")

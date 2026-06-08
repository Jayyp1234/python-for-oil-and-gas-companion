import numpy as np

# Both functions exist.
expect_true(callable(cost), name="cost is a function")
expect_true(callable(best_threshold), name="best_threshold is a function")

# ── Asymmetry / hand check: above every probability, nothing is flagged ──
# With a threshold above the max gas probability, no foot is flagged, so there
# are zero false alarms and EVERY true-gas foot is missed. The cost is then
# exactly COST_MISS * (number of true gas feet) -- a number you can verify by hand.
expect(cost(1.01, gas_proba, is_gas), COST_MISS * int(is_gas.sum()), tol={"abs": 1.0},
       name="threshold above all probs misses every gas foot",
       hint="Nothing flagged -> 0 false alarms, all gas missed -> COST_MISS * (#gas feet).")

# ── Magnitude of the default 0.5 cut-off: tens of millions ──────────────
# At 0.5 the forest catches only about half the gas, so most of the cost is
# bypassed pay at $2M/foot. Loose abs tol -- the teaching point is the order of
# magnitude (tens of $M), not the exact forest-config-sensitive value.
expect(cost_at_half, 22_250_000.0, tol={"abs": 2_000_000.0},
       name="default-0.5 cost ~ $22M of bypassed pay",
       hint="At 0.5 the forest misses ~half the gas; each missed foot costs $2M.")

# ── The optimiser is never worse than the default ───────────────────────
expect_true(best_cost <= cost_at_half,
            name="cost-minimising threshold is no worse than 0.5")

# ── The optimum leans toward recall (below 0.5) ─────────────────────────
# Because a miss costs 40x a false alarm, the cost-minimising cut-off drops well
# below 0.5 into the low-precision / high-recall band. (We anchor a BAND, not the
# exact best_t, which is forest-config sensitive.)
expect_true(best_t < 0.5,
            name="asymmetric costs push the threshold below 0.5")
expect_true(0.02 <= best_t <= 0.20,
            name="best threshold sits in the low-precision/high-recall band",
            hint="With COST_MISS >> COST_FALSE_ALARM the optimum is small (~0.06).")

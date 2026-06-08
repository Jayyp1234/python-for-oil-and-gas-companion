import numpy as np

# optimize_gas_lift exists and the unpacked outputs are present.
expect_true(callable(optimize_gas_lift), name="optimize_gas_lift is a function")
expect_true(gas_alloc is not None and len(gas_alloc) == len(WELL_NAMES),
            name="gas_alloc has one entry per well (6)",
            hint="Return res.x as the first tuple element.")

# ── The optimizer beats an equal split ──────────────────────────────────
# Marginal analysis: shifting gas toward steeper-response wells lifts the total.
expect(total_opt_oil, 4895.0, tol={"abs": 1.0},
       name="optimized field oil ~ 4895 STB/d",
       hint="total_opt_oil = sum(gas_lift_response(q_base, gas_alloc, a, b)).")
expect(total_equal_oil, 4864.925, tol={"abs": 1.0},
       name="equal-split field oil ~ 4864.9 STB/d (583.33 Mscf/d per well)",
       hint="Equal split is total_gas / n per well, then sum the responses.")
expect_true(total_opt_oil > total_equal_oil,
            name="optimization beats equal distribution")

# ── The compressor budget is fully used ─────────────────────────────────
expect(float(gas_alloc.sum()), 3500.0, tol={"abs": 1.0},
       name="total allocated gas equals the 3500 Mscf/d compressor budget",
       hint="With diminishing-but-positive returns, spend the whole budget.")

# ── Percentage improvement anchor ───────────────────────────────────────
expect(pct_improvement, 0.618, tol={"abs": 0.05},
       name="improvement over equal split ~ 0.62%",
       hint="pct = (total_opt_oil - total_equal_oil) / total_equal_oil * 100.")

# ── Allocation respects the bounds ──────────────────────────────────────
expect_true(np.all(gas_alloc >= -1e-6) and np.all(gas_alloc <= WELL_GAS_CAP + 1e-6),
            name="every well's gas is within [0, WELL_GAS_CAP]",
            hint="Bounds are (0, well_cap) for each well.")

import numpy as np

# Both allocators exist and return arrays.
expect_true(callable(allocate_max_oil), name="allocate_max_oil is a function")
expect_true(callable(allocate_max_profit), name="allocate_max_profit is a function")

# ── Max-OIL: the pipeline is filled to the brim ─────────────────────────
# The barrels are unique (= pipeline cap) even though the SPLIT is not, so we
# only ever anchor on total_oil and on feasibility of rates_oil.
expect(total_oil, 2500.0, tol={"abs": 0.5},
       name="max-oil fills the pipeline to capacity (2500 STB/d)",
       hint="total_oil should equal min(sum(MAX_OIL), PIPELINE_BPD) = 2500.")

_ro = np.asarray(rates_oil, dtype=float)
expect_true(_ro.sum() <= PIPELINE_BPD + 1e-6,
            name="rates_oil respects the pipeline cap",
            hint="sum(rates) must be <= PIPELINE_BPD.")
expect_true(np.all(_ro <= MAX_OIL + 1e-6),
            name="rates_oil respects each well's maximum",
            hint="No well may exceed its MAX_OIL.")
expect_true(np.all(_ro >= -1e-6),
            name="rates_oil are all non-negative")

# ── Max-PROFIT: a UNIQUE optimum that drops the costliest well ──────────
# Margins price - cost = [65, 61, 67]: well 2 ($14 op cost) has the worst
# margin, so it is choked to zero and the pipeline fills with wells 1 and 3.
expect(total_profit, 165500.0, tol={"abs": 1.0},
       name="max-profit objective = $165,500/d",
       hint="profit = 67*1500 + 65*1000 (the two high-margin wells fill 2500).")

_rp = np.asarray(rates_profit, dtype=float)
expect_true(_rp[1] < 1.0,
            name="the high-cost well (well 2) is dropped to zero",
            hint="Lowest margin -> first to be choked off when capacity is scarce.")
expect(_rp[0], 1000.0, tol={"abs": 1.0},
       name="well 1 runs at its maximum (1000 STB/d)",
       hint="High-margin wells fill the pipeline up to their own caps.")
expect(_rp[2], 1500.0, tol={"abs": 1.0},
       name="well 3 runs at its maximum (1500 STB/d)",
       hint="Highest-margin well takes all the capacity it can.")

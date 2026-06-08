import numpy as np

# allocate_with_gas exists and the module-scope outputs are populated.
expect_true(callable(allocate_with_gas), name="allocate_with_gas is a function")
expect_true(rates_book is not None and len(rates_book) == len(MAX_OIL),
            name="rates_book is a per-well rate array (length 3)",
            hint="Return result.x from linprog as the first tuple element.")

# ── Book case: at 2.5 MMscf/d the gas limit is SLACK ────────────────────
# The pipeline-filling allocation only burns ~1.92 MMscf/d, so the gas cap
# never bites and total oil is still pipeline-limited at 2500 STB/d (= 13.1).
expect(total_oil_book, 2500.0, tol={"abs": 1.0},
       name="book gas cap 2.5 MMscf/d: total oil = 2500 STB/d (gas is slack)",
       hint="At 2.5 MMscf the gas limit is slack, so oil is still pipeline-limited.")

# Feasibility of the book allocation: liquid and gas both within their caps.
_gas_book = float((np.asarray(rates_book) * GOR).sum() / 1e6)
_liq_book = float(np.asarray(rates_book).sum())
expect_true(_gas_book <= GAS_MAX_MMSCFD + 1e-6,
            name="book allocation respects the gas cap (<= 2.5 MMscf/d)",
            hint="sum(rate_i * GOR_i) / 1e6 must be <= gas_max.")
expect_true(_liq_book <= PIPELINE_BPD + 1e-6,
            name="book allocation respects the pipeline cap (<= 2500 STB/d)")

# ── Tight case: at 0.8 MMscf/d the gas limit BINDS ──────────────────────
# The optimizer keeps the gas-lean well (GOR 400) wide open and chokes the
# rest, landing BELOW the pipeline limit at 1833.33 STB/d.
expect(total_oil_tight, 1833.333, tol={"abs": 1.0},
       name="tight gas cap 0.8 MMscf/d: total oil = 1833.33 STB/d (gas binds)",
       hint="A tight gas cap forces choke-back below the pipeline limit.")

# When the gas constraint binds, gas used equals the cap exactly.
_gas_tight = float((np.asarray(rates_tight) * GOR).sum() / 1e6)
expect(_gas_tight, 0.8, tol={"abs": 1e-3},
       name="tight case burns exactly 0.8 MMscf/d (gas constraint is binding)",
       hint="A binding constraint is satisfied with equality at the optimum.")

# Choking back means the tight case produces strictly less oil than the book case.
expect_true(total_oil_tight < total_oil_book,
            name="tighter gas cap yields strictly less oil than the slack book case")

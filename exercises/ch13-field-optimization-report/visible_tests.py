import numpy as np

# ── The report exists and has the right shape ────────────────────────────
expect_true(callable(field_allocate), name="field_allocate is a function")
expect_true(callable(field_report), name="field_report is a function")
expect_true(isinstance(report, dict), name="report is a dict")
for _k in ('oil_rates', 'total_oil', 'profit_rates', 'total_profit',
           'naive_oil', 'gas_used', 'water_used', 'liquid_used'):
    expect_true(_k in report, name=f"report has key '{_k}'")

# ── Constrained max-oil total (the graded core) ──────────────────────────
# The LP packs oil into the field until a facility binds: water disposal hits
# its 700 bbl/d cap first, capping deliverable oil at ~4,613 STB/d.
expect(report['total_oil'], 4613.39, tol={"abs": 1.0},
       name="constrained max-oil total ~ 4613 STB/d",
       hint="Solve the LP with objective_coeffs = ones; total_oil = sum(rates).")

# ── Naive (every well wide open) is just the sum of the maxes ────────────
expect(report['naive_oil'], 7800.0, tol={"abs": 1e-6},
       name="naive total = sum(MAX_OIL) = 7800 STB/d",
       hint="naive_oil = sum(max_oil) -- no constraints applied.")

# ── Constraints genuinely cost oil ──────────────────────────────────────
expect_true(report['total_oil'] < report['naive_oil'],
            name="constraints reduce achievable oil below the naive sum",
            hint="If total_oil == naive_oil, your constraints aren't binding.")

# ── Which facility binds? Water disposal sits exactly on its 700 cap ─────
expect(report['water_used'], 700.0, tol={"abs": 1.0},
       name="water disposal binds at 700 bbl/d (the limiting facility)",
       hint="water_used = sum(oil_rates * wc/(1-wc)) should equal MAX_WATER.")

# ── Gas and liquid stay within their caps (slack) ───────────────────────
expect_true(report['gas_used'] <= MAX_GAS + 1e-6,
            name="gas usage respects the 4 MMscf/d processing cap")
expect_true(report['liquid_used'] <= MAX_LIQUID + 1e-6,
            name="liquid usage respects the 6000 bbl/d handling cap")

# ── Max-profit objective value ──────────────────────────────────────────
expect(report['total_profit'], 279156.97, tol={"abs": 10.0},
       name="max-profit objective ~ $279,157/d",
       hint="profit objective_coeffs = price - op_cost; total_profit = achieved.")

# ── Oil is a subset of liquid (oil <= liquid total) ─────────────────────
expect_true(report['total_oil'] <= report['liquid_used'] + 1e-6,
            name="oil total cannot exceed total liquid (oil + water)")

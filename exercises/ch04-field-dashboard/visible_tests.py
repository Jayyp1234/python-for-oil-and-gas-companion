import pandas as pd
import matplotlib.pyplot as plt

summary = latest_summary(df)

# One row per well, with the derived columns.
expect(len(summary), 5, name="summary has one row per well")
for _col in ["water_cut", "gor", "mom_oil_change"]:
    expect_true(_col in summary.columns, name=f"summary has a {_col} column")

# Field oil total equals the sum of the wells' latest oil.
totals = field_total(summary)
expect(totals["oil_bopd"], int(summary["oil_bopd"].sum()),
       name="field_total oil = sum of wells")

# The 2x3 dashboard exists (6 panels).
_axes = plt.gcf().get_axes()
expect_true(len(_axes) >= 6, name="2x3 dashboard has six panels",
            hint="fig, axes = plt.subplots(2, 3, ...)")

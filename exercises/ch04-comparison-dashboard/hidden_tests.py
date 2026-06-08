import pandas as pd
import matplotlib.pyplot as plt

# 4 wells * 12 months.
expect(len(df), 48, name="long frame has 48 rows")

derived = add_derived(df)
# add_derived must not mutate the original frame.
expect_true("water_cut" not in df.columns, name="add_derived works on a copy")

# OD-001, month 1: GOR = 900 * 1000 / 1800 = 500 scf/bbl.
_r1 = derived[(derived["well"] == "OD-001") & (derived["month"] == 1)].iloc[0]
expect(float(_r1["gor"]), 500.0, tol={"abs": 1e-9}, name="OD-001 month 1 GOR → 500")

# OD-002, month 1: water 300 / (900 + 300) = 0.25.
_r2 = derived[(derived["well"] == "OD-002") & (derived["month"] == 1)].iloc[0]
expect(float(_r2["water_cut"]), 0.25, tol={"abs": 1e-9}, name="OD-002 month 1 water cut → 0.25")

# Each of the four panels carries one line per well.
_axes = plt.gcf().get_axes()
for i, _ax in enumerate(_axes[:4]):
    expect_true(len(_ax.lines) >= 4, name=f"panel {i} has a line per well")

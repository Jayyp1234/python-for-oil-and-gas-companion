import pandas as pd
import matplotlib.pyplot as plt

derived = add_derived(df)

# The two derived columns exist.
expect_true("water_cut" in derived.columns and "gor" in derived.columns,
            name="add_derived adds water_cut and gor",
            hint="out = df.copy(); out['water_cut'] = ...; out['gor'] = ...")

# OD-001, month 1: water 120 / (1800 + 120) = 0.0625.
_r = derived[(derived["well"] == "OD-001") & (derived["month"] == 1)].iloc[0]
expect(float(_r["water_cut"]), 0.0625, tol={"abs": 1e-9},
       name="OD-001 month 1 water cut → 0.0625")

# The 2x2 dashboard exists.
_axes = plt.gcf().get_axes()
expect_true(len(_axes) >= 4, name="2x2 dashboard has four panels",
            hint="fig, axes = plt.subplots(2, 2, ...)")

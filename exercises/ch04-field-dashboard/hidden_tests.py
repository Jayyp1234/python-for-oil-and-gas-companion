import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.collections import PathCollection
from matplotlib.patches import Rectangle

summary = latest_summary(df)
_byname = {r["well"]: r for _, r in summary.iterrows()}

# Summary uses the LATEST month. Cross-check against df directly.
_last = df["month"].max()
_od5_last = df[(df["well"] == "OD-005") & (df["month"] == _last)]["oil_bopd"].iloc[0]
expect(int(_byname["OD-005"]["oil_bopd"]), int(_od5_last),
       name="summary oil is the latest month's value")

# water_cut for OD-002 latest month, recomputed from df.
_r = df[(df["well"] == "OD-002") & (df["month"] == _last)].iloc[0]
expect(float(_byname["OD-002"]["water_cut"]),
       float(_r["water_bwpd"] / (_r["oil_bopd"] + _r["water_bwpd"])),
       tol={"abs": 1e-9}, name="OD-002 latest water cut")

# Every well is declining, so month-over-month oil change is negative.
expect_true((summary["mom_oil_change"] < 0).all(),
            name="all wells declined month-over-month")

# field_total sums water and gas too.
totals = field_total(summary)
expect(totals["water_bwpd"], int(summary["water_bwpd"].sum()), name="field water total")
expect(totals["gas_mscfd"], int(summary["gas_mscfd"].sum()), name="field gas total")

# The figure carries a scatter (oil vs water cut) and a stacked/contribution bar.
_axes = plt.gcf().get_axes()
expect_true(any(any(isinstance(c, PathCollection) for c in ax.collections) for ax in _axes),
            name="oil-vs-water-cut scatter present")
expect_true(any(sum(1 for p in ax.patches if isinstance(p, Rectangle)) >= 5 for ax in _axes),
            name="stacked oil-contribution bars present")

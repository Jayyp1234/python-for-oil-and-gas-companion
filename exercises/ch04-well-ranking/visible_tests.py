import pandas as pd
import matplotlib.pyplot as plt

# Higher-better: the top oil well scores 100, the bottom scores 0.
_oil_n = dict(zip(metrics["well"], normalize_higher_better(metrics["oil_bopd"])))
expect(_oil_n["OD-005"], 100.0, tol={"abs": 1e-9}, name="best oil rate normalises to 100")
expect(_oil_n["OD-002"], 0.0, tol={"abs": 1e-9}, name="worst oil rate normalises to 0")

# OD-005 is best on every metric → composite 100.
_score = dict(zip(metrics["well"], composite_score(metrics)))
expect(_score["OD-005"], 100.0, tol={"abs": 1e-6}, name="OD-005 composite → 100")

# It ranks first.
_ranked = rank_wells(metrics)
expect(_ranked.iloc[0]["well"], "OD-005", name="OD-005 ranks #1",
       hint="Sort by score descending, then reset_index.")

# Horizontal bar per well.
_ax = plt.gcf().get_axes()[0]
expect_true(len(_ax.patches) >= 5, name="one horizontal bar per well",
            hint="ax.barh(ranked['well'], ranked['score'])")

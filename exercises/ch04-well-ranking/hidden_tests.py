import pandas as pd

# Lower-better: the smallest water cut scores 100, the largest scores 0.
_wc_n = dict(zip(metrics["well"], normalize_lower_better(metrics["water_cut"])))
expect(_wc_n["OD-005"], 100.0, tol={"abs": 1e-9}, name="lowest water cut → 100")
expect(_wc_n["OD-002"], 0.0, tol={"abs": 1e-9}, name="highest water cut → 0")

_score = dict(zip(metrics["well"], composite_score(metrics)))
# OD-001: 0.4*60 + 0.3*66.667 + 0.15*88.235 + 0.15*80 = 69.235.
expect(_score["OD-001"], 69.235294, tol={"abs": 1e-3}, name="OD-001 composite ≈ 69.24")
expect(_score["OD-002"], 0.0, tol={"abs": 1e-9}, name="OD-002 composite → 0 (worst on all)")

# Full ranking order, best to worst.
_ranked = rank_wells(metrics)
expect(list(_ranked["well"]), ["OD-005", "OD-001", "OD-009", "OD-007", "OD-002"],
       name="full ranking order")
expect(int(_ranked.iloc[0]["rank"]), 1, name="rank column is 1-based")
expect(int(_ranked.iloc[-1]["rank"]), 5, name="last rank is 5")

# Ranking must not mutate the original metrics frame.
expect_true("score" not in metrics.columns, name="rank_wells works on a copy")

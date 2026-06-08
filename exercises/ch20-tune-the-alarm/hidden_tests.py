import numpy as np

# ── (a) RESPONDS to the thresholds argument -- not a hardcoded dict ─────
# Fresh thresholds the visible test never used; the keys alone defeat a constant.
_fresh = sweep_stale(KPIS, thresholds=(0, 2, 4))
expect_true(set(_fresh.keys()) == {0, 2, 4},
            name="sweep_stale returns the requested thresholds, not a fixed set")
expect(_fresh[2], int((KPIS.days_stale > 2).sum()), tol={"abs": 0},
       name="count at threshold 2 matches an independent recompute")
expect(_fresh[4], int((KPIS.days_stale > 4).sum()), tol={"abs": 0},
       name="count at threshold 4 matches an independent recompute")

# ── (b) FRESH FIELD: counts recompute correctly and stay monotone ───────
_k2 = well_kpis(make_field(seed=303))
_s2 = sweep_stale(_k2, thresholds=(0, 1, 2, 3))
for _t in (0, 1, 2, 3):
    expect(_s2[_t], int((_k2.days_stale > _t).sum()), tol={"abs": 0},
           name=f"fresh field: count at threshold {_t} matches a from-scratch recompute")
expect_true(_s2[0] >= _s2[1] >= _s2[2] >= _s2[3],
            name="fresh field: flag count is non-increasing in the threshold")

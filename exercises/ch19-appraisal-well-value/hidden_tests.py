import numpy as np


# ── INDEPENDENT RECOMPUTE on a FRESH seed -- the anti-hardcode lock ──────
# The percentiles are nearly seed-stable to the nearest MMSTB, so a hardcoded
# 30.3 / 43.4 would slip past a loose check. The lock is a from-scratch recompute
# at the fourth decimal on a seed the visible test never used.
def _sample(area_args, seed, K=10000):
    rng = np.random.default_rng(seed)
    area = rng.triangular(*area_args, K)
    net = rng.normal(34, 3.5, K)
    phi = rng.normal(0.24, 0.025, K)
    sw = rng.normal(0.30, 0.05, K)
    bo = rng.normal(1.25, 0.05, K)
    return stoiip_of(area, net, phi, sw, bo)


_seed = 4242
_base = np.percentile(_sample(AREA_BASE, _seed), [10, 50, 90])
_tight = np.percentile(_sample(AREA_TIGHT, _seed), [10, 50, 90])
_v = appraisal_voi(seed=_seed)

# (a) the student's percentiles match the independent recompute exactly ──
expect(_v["p90_base"], float(_base[0]), tol={"abs": 1e-6},
       name="fresh seed: base P90 matches an independent Monte-Carlo recompute",
       hint="sample_stoiip must draw area, net, phi, sw, bo in that exact order.")
expect(_v["p10_base"], float(_base[2]), tol={"abs": 1e-6},
       name="fresh seed: base P10 matches an independent recompute")
expect(_v["p90_tight"], float(_tight[0]), tol={"abs": 1e-6},
       name="fresh seed: tightened P90 matches an independent recompute")
expect(_v["range_after"], float(_tight[2] - _tight[0]), tol={"abs": 1e-6},
       name="fresh seed: tightened range matches an independent recompute")

# (b) The VOI relationships hold on the fresh seed (structural, not seed luck) ──
expect_true(_v["range_after"] < _v["range_before"],
            name="fresh seed: the appraisal still narrows the P10-P90 range")
expect_true(_v["p90_tight"] > _v["p90_base"],
            name="fresh seed: the appraisal still lifts P90 (removes downside)")
expect_true(20 < _v["shrink_pct"] < 35,
            name="fresh seed: the range shrinks ~a quarter to a third (area-dominated)")

# (c) sample_stoiip responds to its seed argument (not a fixed array) ────
_a = float(np.percentile(sample_stoiip(AREA_BASE, 111), 90))
_b = float(np.percentile(sample_stoiip(AREA_BASE, 222), 90))
expect_true(abs(_a - _b) > 1e-9,
            name="sample_stoiip produces seed-dependent draws (not a constant array)")
expect(_a, float(np.percentile(_sample(AREA_BASE, 111), 90)), tol={"abs": 1e-6},
       name="sample_stoiip(seed=111) matches an independent recompute")

# (d) Only AREA changed: net/phi/sw/bo draws are identical between cases ──
# So the P50 barely moves while the range collapses -- a controlled experiment.
expect_true(abs(_v["p50_tight"] - _v["p50_base"]) < 0.06 * _v["p50_base"],
            name="fresh seed: P50 barely moves -- only the AREA knowledge changed",
            hint="A fixed draw order means tightening area does not disturb the other inputs.")

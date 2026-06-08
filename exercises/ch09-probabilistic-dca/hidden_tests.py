import numpy as np


# ── 1) Exact percentile recompute on the real sample (tight) ─────────────
# A hardcoded {p90,p50,p10} would have to match np.percentile to <1e-6 bbl.
expect(result["p90"], float(np.percentile(EUR_SAMPLES, 10)), tol={"abs": 1e-6},
       name="p90 is exactly the 10th percentile")
expect(result["p50"], float(np.percentile(EUR_SAMPLES, 50)), tol={"abs": 1e-6},
       name="p50 is exactly the 50th percentile")
expect(result["p10"], float(np.percentile(EUR_SAMPLES, 90)), tol={"abs": 1e-6},
       name="p10 is exactly the 90th percentile")

# Every reported value lands inside the sample range (a real percentile must).
_lo, _hi = float(EUR_SAMPLES.min()), float(EUR_SAMPLES.max())
expect_true(all(_lo <= result[k] <= _hi for k in ("p90", "p50", "p10")),
            name="every P-value lies within [min, max] of the sample")


# ── 2) FRESH input array - defeats hardcoding to EUR_SAMPLES ─────────────
# A different, asymmetric distribution where the answers are not the embedded
# numbers. p_values must compute, not memorize.
_fresh = np.array(
    [10.0, 20.0, 30.0, 40.0, 50.0, 60.0, 70.0, 80.0, 90.0, 100.0,
     150.0, 200.0, 250.0, 300.0, 400.0, 500.0, 700.0, 900.0, 1200.0, 2000.0],
    dtype=float,
)
_fresh_res = p_values(_fresh)
expect(_fresh_res["p90"], float(np.percentile(_fresh, 10)), tol={"abs": 1e-6},
       name="fresh: p90 == 10th percentile")
expect(_fresh_res["p50"], float(np.percentile(_fresh, 50)), tol={"abs": 1e-6},
       name="fresh: p50 == 50th percentile")
expect(_fresh_res["p10"], float(np.percentile(_fresh, 90)), tol={"abs": 1e-6},
       name="fresh: p10 == 90th percentile")
expect_true(_fresh_res["p90"] < _fresh_res["p50"] < _fresh_res["p10"],
            name="fresh: exceedance ordering holds",
            hint="Exceedance: low P-number -> high EUR threshold.")


# ── 3) Convention anchor: P maps to the (100 - P) percentile index ───────
# This is the heart of the exceedance convention. If a learner swaps p10/p90
# (the classic mistake), this catches it on a known-asymmetric sample.
_anchor = np.array([100.0, 120.0, 140.0, 160.0, 200.0, 260.0, 340.0,
                    460.0, 640.0, 1000.0], dtype=float)
_anchor_res = p_values(_anchor)
for _p_label, _pct_idx in (("p90", 10), ("p50", 50), ("p10", 90)):
    expect(_anchor_res[_p_label], float(np.percentile(_anchor, _pct_idx)),
           tol={"abs": 1e-6},
           name=f"anchor: {_p_label} == {_pct_idx}th percentile")
# The optimistic estimate must be the LARGER number on this skewed sample.
expect_true(_anchor_res["p10"] > _anchor_res["p90"],
            name="anchor: optimistic P10 exceeds conservative P90",
            hint="P10 EUR (90th pct) > P90 EUR (10th pct).")


# ── 4) Median consistency on an even-length sample ───────────────────────
# np.percentile(.,50) == np.median; verify the function agrees on both arrays.
expect(p_values(EUR_SAMPLES)["p50"], float(np.median(EUR_SAMPLES)), tol={"abs": 1e-6},
       name="p50 equals the median on EUR_SAMPLES")
expect(_fresh_res["p50"], float(np.median(_fresh)), tol={"abs": 1e-6},
       name="p50 equals the median on the fresh sample")


# ── 5) Sample is the intended grid: 200 finite EUR realizations ──────────
expect(len(EUR_SAMPLES), 200, name="EUR_SAMPLES has 200 realizations")
expect_true(bool(np.all(np.isfinite(EUR_SAMPLES))),
            name="every EUR realization is finite",
            hint="All grid b-factors are < 1, so hyperbolic EUR stays finite.")
expect_true(bool(np.all(EUR_SAMPLES > 0.0)),
            name="every EUR realization is positive")

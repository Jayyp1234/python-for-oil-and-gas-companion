# result is the {p90, p50, p10} dict from p_values(EUR_SAMPLES).
expect_true(isinstance(result, dict), name="p_values returns a dict")
_required = {"p90", "p50", "p10"}
expect_true(_required <= set(result),
            name="result has keys p90, p50, p10")

# The exceedance ordering is non-negotiable: P90 (conservative) < P50 < P10.
expect_true(result["p90"] < result["p50"] < result["p10"],
            name="exceedance ordering p90 < p50 < p10",
            hint="P90 is the LOW estimate (10th pct), P10 is the HIGH estimate (90th pct).")

# Each value matches np.percentile recomputed on EUR_SAMPLES (tol abs 1.0 bbl).
expect(result["p90"], float(np.percentile(EUR_SAMPLES, 10)), tol={"abs": 1.0},
       name="p90 == 10th percentile of EUR_SAMPLES")
expect(result["p50"], float(np.percentile(EUR_SAMPLES, 50)), tol={"abs": 1.0},
       name="p50 == 50th percentile of EUR_SAMPLES")
expect(result["p10"], float(np.percentile(EUR_SAMPLES, 90)), tol={"abs": 1.0},
       name="p10 == 90th percentile of EUR_SAMPLES")

# P50 is the median of the sample.
expect(result["p50"], float(np.median(EUR_SAMPLES)), tol={"abs": 1.0},
       name="p50 sits at the sample median")

# ── Both functions exist and the VOI summary has the expected keys ──────
expect_true(callable(sample_stoiip) and callable(appraisal_voi),
            name="sample_stoiip and appraisal_voi are functions")
expect_true({"p90_base", "p10_base", "range_before", "range_after", "shrink_pct",
             "p90_tight"} <= set(voi),
            name="appraisal_voi returns the percentile + range summary keys")

# ── Base-case STOIIP percentiles (verified, seed=7, K=10000) ────────────
expect(voi["p90_base"], 30.3, tol={"abs": 0.6},
       name="base P90 STOIIP ~ 30.3 MMSTB (right at the 30-MMSTB threshold)",
       hint="P90 is the 10th-percentile (conservative low) STOIIP.")
expect(voi["p50_base"], 43.4, tol={"abs": 0.6}, name="base P50 STOIIP ~ 43 MMSTB")
expect(voi["p10_base"], 60.2, tol={"abs": 0.8}, name="base P10 STOIIP ~ 60 MMSTB")
expect(voi["range_before"], 29.9, tol={"abs": 1.0},
       name="base P10-P90 range ~ 30 MMSTB (wide -- area is poorly known)")

# ── After the appraisal: the range collapses and P90 rises ──────────────
expect(voi["range_after"], 21.8, tol={"abs": 1.0},
       name="after appraisal the P10-P90 range shrinks to ~22 MMSTB")
expect(voi["shrink_pct"], 27.2, tol={"abs": 3},
       name="tightening area shrinks the range by ~27%",
       hint="shrink_pct = (1 - range_after / range_before) * 100.")
expect_true(voi["p90_tight"] > voi["p90_base"],
            name="the appraisal LIFTS P90 -- it removes downside, not upside",
            hint="A tighter area pulls the low tail up toward the mode.")
expect_true(voi["range_after"] < voi["range_before"],
            name="the appraisal genuinely narrows the uncertainty band")

summary = count_nulls_by_curve(LAS_TEXT)

# Worst curve first: NPHI has 4 of 10 null = 40%.
expect(summary.iloc[0]["curve"], "NPHI", name="NPHI is the worst curve (sorted first)")
expect(float(summary.iloc[0]["null_pct"]), 40.0, tol={"abs": 0.01}, name="NPHI is 40% null")

# RT has 1 of 10 null = 10%.
_rt = summary[summary["curve"] == "RT"].iloc[0]
expect(float(_rt["null_pct"]), 10.0, tol={"abs": 0.01}, name="RT is 10% null")

# Only NPHI exceeds the 20% reliability threshold.
expect(unreliable_curves(summary), ["NPHI"],
       name="unreliable_curves → ['NPHI']",
       hint="Keep curves whose null_pct is strictly greater than the threshold.")

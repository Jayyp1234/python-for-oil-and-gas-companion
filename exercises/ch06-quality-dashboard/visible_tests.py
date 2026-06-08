r = data_quality_report(df)

# 20 (OD-001) + 19 (OD-002, one month skipped) + 1 duplicate = 40.
expect(r["n_records"], 40, name="40 total records")

# One negative rate, one duplicate export.
expect(r["n_impossible"], 1, name="one impossible (negative) rate")
expect(r["n_duplicates"], 1, name="one duplicate well-date")

# 3 hard faults (negative + missing + duplicate) out of 40 -> 92.5%.
expect(float(r["readiness_score"]), 92.5, tol={"abs": 0.1},
       name="readiness score = 92.5%",
       hint="Hard faults = missing OR impossible OR duplicate; score = 100*(1 - bad/n).")

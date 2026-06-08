df, summary = load_and_clean_production(records)

# Reported what it fixed.
expect(summary["n_input"], 8, name="8 input records")
expect(summary["n_duplicates_removed"], 1, name="one duplicate removed")
expect(summary["n_negative_fixed"], 1, name="one negative rate fixed")

# 8 input - 1 duplicate = 7 rows.
expect(len(df), 7, name="7 rows after dedup")

# water_cut for OD-002 month 1 = 300 / (1800 + 300).
_r = df[(df["well_id"] == "OD-002") & (df["date"] == pd.Timestamp("2023-01-01"))].iloc[0]
expect(float(_r["water_cut"]), 0.142857, tol={"abs": 1e-4},
       name="OD-002 month-1 water cut",
       hint="water_cut = water / (oil + water).")

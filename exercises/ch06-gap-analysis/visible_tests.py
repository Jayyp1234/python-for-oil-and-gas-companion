gaps = find_production_gaps(prod, "well_id", "date")

# Two wells have gaps (OD-002, OD-003); OD-001 is continuous.
expect(len(gaps), 2, name="two gaps found across the field")
expect_true("OD-001" not in set(gaps["well_id"]),
            name="continuously-reported well has no gap")

# OD-002's shut-in is a 2-month gap starting March.
_od2 = gaps[gaps["well_id"] == "OD-002"].iloc[0]
expect(int(_od2["gap_months"]), 2, name="OD-002 gap spans 2 months")
expect(_od2["gap_start"], pd.Timestamp("2023-03-01"),
       name="OD-002 gap starts 2023-03",
       hint="Build the expected MS range, then find the months with no record.")

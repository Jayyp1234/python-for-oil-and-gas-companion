import math

# Output is a DataFrame with the right shape and columns.
expect_true(isinstance(clean, type(raw)),
            name="clean is a DataFrame")
expect(len(clean), 12, name="clean has 12 rows (no rows dropped)")

# Required derived columns
for col in ("oil_bopd", "water_bwpd", "total_liquid_bpd", "water_cut_pct"):
    expect_true(col in clean.columns, name=f"{col} present in clean")

# OD-001 had no bad data - values must be unchanged.
od001 = clean[clean["well"] == "OD-001"].sort_values("date").reset_index(drop=True)
expect(float(od001["oil_bopd"].iloc[0]), 1842.0, tol={"abs": 1e-9}, name="OD-001 month 1 oil")
expect(float(od001["oil_bopd"].iloc[2]), 1735.0, tol={"abs": 1e-9}, name="OD-001 month 3 oil")

# OD-003 month 1 had 12,500 (impossible). With months [NaN, 1200, NaN], month 3
# is also a sensor error (-50 → NaN). Linear interpolation against neighbors:
# only month 2 (1200) is known after marking; both month 1 and month 3 must
# be filled, but only month 1 has a valid neighbor on one side. Pandas will
# back-fill via interpolate(limit=2) - so month 1 should land at 1200 (value
# of nearest known neighbor at month 2), and month 3 also at 1200.
od003 = clean[clean["well"] == "OD-003"].sort_values("date").reset_index(drop=True)
expect_true(not math.isnan(float(od003["oil_bopd"].iloc[1])),
            name="OD-003 month 2 (1200) preserved",
            hint="Month 2 was the only valid datapoint for OD-003.")
expect(float(od003["oil_bopd"].iloc[1]), 1200.0, tol={"abs": 1e-9},
       name="OD-003 month 2 oil = 1200")

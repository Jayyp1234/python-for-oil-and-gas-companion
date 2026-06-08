r = data_quality_report(df)

# Missing is one water reading (meter failure); oil has none.
expect(r["missing_by_col"]["water_bwpd"], 1, name="one missing water reading")
expect(r["missing_by_col"]["oil_bopd"], 0, name="no missing oil readings")

# OD-002 skipped one month -> one reporting gap month.
expect(r["gaps_total"], 1, name="one reporting-gap month")

# Two statistical outliers: OD-001's -40 and OD-002's 7000 spike.
expect(r["outliers_total"], 2, name="two 3-sigma outliers across the field")

# Date span runs Jan-2023 .. Aug-2024 (20 monthly steps).
expect(r["date_range"][0], pd.Timestamp("2023-01-01"), name="earliest date")
expect(r["date_range"][1], pd.Timestamp("2024-08-01"), name="latest date")

# Readiness sits in a believable band, not 0 or 100.
expect_true(90.0 < r["readiness_score"] < 95.0, name="readiness is a realistic mid-90s")

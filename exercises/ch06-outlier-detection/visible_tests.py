out = flag_outliers(df, "well_id", "oil_bopd")

# Exactly one outlier: the planted OD-001 spike.
expect(len(out), 1, name="exactly one outlier flagged")
_row = out.iloc[0]
expect(_row["well_id"], "OD-001", name="the outlier is in OD-001")
expect(int(_row["oil_bopd"]), 5500, name="the flagged value is the 5500 spike")

# Its z-score is well beyond 3 sigma.
expect_true(abs(_row["z_score"]) > 3.0, name="spike z-score exceeds 3 sigma",
            hint="z = (value - well_mean) / well_std.")

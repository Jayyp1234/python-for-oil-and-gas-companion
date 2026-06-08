out = flag_outliers(df, "well_id", "oil_bopd")

# The clean well never appears.
expect_true("OD-002" not in set(out["well_id"]), name="clean well OD-002 not flagged")

# The spike is month 11.
expect(int(out.iloc[0]["month"]), 11, name="outlier is OD-001 month 11")

# Running on OD-002 alone yields nothing.
_clean = flag_outliers(df[df["well_id"] == "OD-002"], "well_id", "oil_bopd")
expect(len(_clean), 0, name="no outliers in a smoothly declining well")

# A very high threshold flags nothing even with the spike present.
expect(len(flag_outliers(df, "well_id", "oil_bopd", n_sigma=10.0)), 0,
       name="n_sigma=10 flags nothing")

# z_score column is present on the output.
expect_true("z_score" in out.columns, name="output has a z_score column")

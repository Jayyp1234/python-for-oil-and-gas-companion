df, summary = load_and_clean_production(records)

# date is a real datetime.
expect_true(str(df["date"].dtype).startswith("datetime"), name="date parsed to datetime")

# The negative oil rate became NaN (not left as -50).
_neg = df[(df["well_id"] == "OD-001") & (df["date"] == pd.Timestamp("2023-03-01"))].iloc[0]
expect_true(pd.isna(_neg["oil_bopd"]), name="negative oil replaced with NaN")

# Remaining missing = the NaN'd oil + the meter-failure water.
expect(summary["n_missing"], 2, name="2 missing values remain (oil + water)")

# cum_oil for clean well OD-002 = sum of oil*days: 1800*31 + 1750*28 + 1700*31.
_od2 = df[df["well_id"] == "OD-002"].sort_values("date")
expect(float(_od2["cum_oil_bbl"].iloc[-1]), 157500.0, tol={"abs": 1.0},
       name="OD-002 cumulative oil = 157,500 bbl")

# The duplicate is gone: OD-001 has exactly one 2023-02-01 row.
_feb = df[(df["well_id"] == "OD-001") & (df["date"] == pd.Timestamp("2023-02-01"))]
expect(len(_feb), 1, name="duplicate well-date collapsed to one row")

merged = merge_well_data(headers, prod)

# Header columns now ride along with every production row.
expect_true("operator" in merged.columns and "field" in merged.columns,
            name="merge brings in header columns")
expect(len(merged), len(prod), name="merge keeps one row per production record")

# OD-003 is the biggest producer.
expect(top_producer(prod), "OD-003", name="OD-003 is the top producer")

# OD-003 cum = 3100*31 + 3000*28 + 2950*31 = 271,550; field total = 640,550.
contrib = well_contribution(prod)
_od3 = contrib[contrib["well"] == "OD-003"].iloc[0]
expect(float(_od3["pct_of_field"]), 42.39, tol={"abs": 0.05},
       name="OD-003 is ~42.4% of field",
       hint="cum_oil_bbl = sum of oil_bopd*days_on per well; pct = 100*well/field total.")

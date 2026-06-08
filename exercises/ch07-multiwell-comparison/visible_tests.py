table = compare_wells(WELLS)

# One row per well.
expect(len(table), 3, name="three wells in the comparison table")
expect_true(set(table["well"]) == {"OD-001", "OD-003", "OD-007"},
            name="all three OML 58 wells present",
            hint="Add a 'well' column for each well in compare_wells.")

# Net-to-gross is a fraction, net pay is non-negative.
expect_true(((table["n2g"] >= 0) & (table["n2g"] <= 1)).all(),
            name="every n2g lies in 0..1",
            hint="n2g = net_pay_ft / gross_ft.")
expect_true((table["net_pay_ft"] >= 0).all(),
            name="net_pay_ft is never negative")

# Table is sorted by net pay, thickest first.
expect_true(list(table["net_pay_ft"]) == sorted(table["net_pay_ft"], reverse=True),
            name="rows sorted by net_pay_ft descending",
            hint="sort_values('net_pay_ft', ascending=False).reset_index(drop=True)")

# OD-007 has the thickest pay sand (300 ft) -> it must rank first.
expect(table["well"].iloc[0], "OD-007",
       name="thickest pay sand (OD-007) ranks first")

# n2g for the first row recomputes from its own net/gross.
_top = table.iloc[0]
expect(float(_top["n2g"]), float(_top["net_pay_ft"]) / float(_top["gross_ft"]),
       tol={"abs": 1e-9}, name="n2g = net_pay_ft / gross_ft (top row)")

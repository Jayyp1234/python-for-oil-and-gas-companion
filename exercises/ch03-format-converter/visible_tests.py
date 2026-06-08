_grouped = group_by_well(records)

# Three wells, each with three months, sorted ascending.
expect_true(set(_grouped.keys()) == {"OD-001", "OD-003", "OD-005"},
            name="grouped by the three wells")
expect(len(_grouped["OD-001"]), 3, name="OD-001 has 3 monthly records")
expect([r["month"] for r in _grouped["OD-001"]], [1, 2, 3],
       name="OD-001 records sorted by month",
       hint="Sort each well's list with key=lambda r: r['month'].")

# OD-001 average oil = (1500 + 1460 + 1420) / 3.
_summ = {s["well"]: s for s in well_summary(records)}
expect(_summ["OD-001"]["avg_oil_bopd"], 1460.0, name="OD-001 avg oil → 1460 bopd")

# The round trip through JSON preserves the totals.
expect(round_trip_ok(records), True, name="JSON round trip is lossless")

# Sorting holds for a well whose rows arrived scrambled (OD-003: 1,3,2).
_grouped = group_by_well(records)
expect([r["month"] for r in _grouped["OD-003"]], [1, 2, 3],
       name="OD-003 also sorted by month")

_summ = {s["well"]: s for s in well_summary(records)}
expect(len(_summ), 3, name="one summary row per well")

# Cumulative oil = sum of rates * 30 days. OD-005: (800+790+770)*30.
expect(_summ["OD-005"]["cum_oil_bbl"], 70800, name="OD-005 cumulative oil → 70,800 bbl")

# Latest water cut uses the LAST month (OD-003 month 3: 420 / (1100+420)).
expect(_summ["OD-003"]["latest_water_cut"], 0.276316, tol={"abs": 1e-4},
       name="OD-003 latest water cut from month 3")

# avg water for OD-005 = (50 + 60 + 75) / 3.
expect(_summ["OD-005"]["avg_water_bwpd"], 61.666667, tol={"abs": 1e-4}, name="OD-005 avg water")

# Round trip must compare equal totals, not just return True blindly:
# total oil across all records.
_total_oil = sum(r["oil_bopd"] for r in records)
expect(_total_oil, 10190, name="sanity: total oil across all records")
expect(round_trip_ok(records), True, name="round trip lossless on the given data")

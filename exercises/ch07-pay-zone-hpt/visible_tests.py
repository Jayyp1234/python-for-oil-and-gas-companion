zones = pay_zones(logs, STEP_FT)

# The canonical log has exactly one bookable pay zone after the thin-sliver cut.
expect(len(zones), 1, name="one continuous pay zone booked")

top, base, thick = zones[0]

# It is the OIL PAY sand: 7400-7600 ft, ~200 ft thick.
expect(top, 7400.0, tol={"abs": 0.5}, name="pay zone top ~7400 ft")
expect(base, 7600.0, tol={"abs": 0.5}, name="pay zone base ~7600 ft")
expect(thick, 200.0, tol={"abs": 1.0}, name="pay zone thickness ~200 ft")

# Zone stats are physical: an oil sand has low Sw and a real HPT.
st = zone_stats(logs, top, base)
expect_true(st["sw"] < 0.30, name="oil pay has low mean Sw (< 0.30)")
expect_true(st["hpt"] > 0.0, name="hydrocarbon pore thickness is positive")

# rank_zones puts the best (only) zone first.
ranked = rank_zones(logs)
expect_true(len(ranked) >= 1, name="rank_zones returns at least one zone")
expect(ranked[0]["top_ft"], 7400.0, tol={"abs": 0.5},
       name="best-ranked zone is the oil pay sand")

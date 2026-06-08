# Fresh two-zone completion so a hardcoded "180 / 1590" answer fails.
_zones = [
    {"formation": "A", "top_ft": 1000, "bottom_ft": 1040, "shots_per_ft": 4, "perm_md": 100, "skin": 1.0},
    {"formation": "B", "top_ft": 2000, "bottom_ft": 2010, "shots_per_ft": 6, "perm_md": 300, "skin": 3.0},
]

expect(net_pay_ft(_zones), 50, name="net_pay_ft generalises (40 + 10)")
expect(total_perforations(_zones), 220, name="total_perforations generalises (160 + 60)")

# zone_flow_index: A = 100*40/(7+1) = 500.0 ; B = 300*10/(7+3) = 300.0
expect(zone_flow_index(_zones[0]), 500.0, name="zone_flow_index of zone A")
expect(zone_flow_index(_zones[1]), 300.0, name="zone_flow_index of zone B")

# Contributions must sum to 100 and split 500:300 → 62.5% / 37.5%.
_split = flow_contribution(_zones)
expect(sum(_split.values()), 100.0, name="flow contributions sum to 100%")
expect(_split["A"], 62.5, name="zone A is 500/800 of flow")
expect(_split["B"], 37.5, name="zone B is 300/800 of flow")

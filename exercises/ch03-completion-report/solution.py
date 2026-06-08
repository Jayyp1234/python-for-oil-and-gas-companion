import json

COMPLETION_JSON = """
{
  "well": "OD-003",
  "field": "OML 58",
  "zones": [
    {"formation": "E2.0 Sand", "top_ft": 9650,  "bottom_ft": 9710,  "shots_per_ft": 6,  "perm_md": 250, "skin": 2.5},
    {"formation": "E3.0 Sand", "top_ft": 9820,  "bottom_ft": 9905,  "shots_per_ft": 12, "perm_md": 480, "skin": 1.0},
    {"formation": "E5.0 Sand", "top_ft": 10120, "bottom_ft": 10155, "shots_per_ft": 6,  "perm_md": 120, "skin": 4.0}
  ]
}
"""

completion = json.loads(COMPLETION_JSON)

LN_RE_RW = 7.0


def net_pay_ft(zones):
    return sum(z["bottom_ft"] - z["top_ft"] for z in zones)


def total_perforations(zones):
    return sum((z["bottom_ft"] - z["top_ft"]) * z["shots_per_ft"] for z in zones)


def zone_flow_index(zone):
    thickness_ft = zone["bottom_ft"] - zone["top_ft"]
    return zone["perm_md"] * thickness_ft / (LN_RE_RW + zone["skin"])


def flow_contribution(zones):
    total = sum(zone_flow_index(z) for z in zones)
    return {z["formation"]: 100.0 * zone_flow_index(z) / total for z in zones}


# A formatted completion summary - the kind you'd paste into a well file.
print(f"Completion summary - {completion['well']} ({completion['field']})")
print(f"  Net pay:      {net_pay_ft(completion['zones']):>6.0f} ft")
print(f"  Perforations: {total_perforations(completion['zones']):>6.0f} shots")
for formation, pct in flow_contribution(completion["zones"]).items():
    print(f"  {formation:<12} {pct:5.1f}% of flow")

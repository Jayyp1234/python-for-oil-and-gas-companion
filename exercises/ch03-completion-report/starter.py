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

# ln(re/rw) - typical drainage term in the productivity denominator.
LN_RE_RW = 7.0


def net_pay_ft(zones):
    """Total perforated thickness across all zones, in feet."""
    # TODO
    pass


def total_perforations(zones):
    """Total shots = thickness_ft * shots_per_ft, summed over all zones."""
    # TODO
    pass


def zone_flow_index(zone):
    """Relative flow capacity: perm_md * net_thickness / (LN_RE_RW + skin)."""
    # TODO
    pass


def flow_contribution(zones):
    """Map each formation to its percent of total flow index (sums to 100)."""
    # TODO
    pass


print(f"Net pay:       {net_pay_ft(completion['zones'])} ft")
print(f"Perforations:  {total_perforations(completion['zones'])} shots")
print(f"Flow split:    {flow_contribution(completion['zones'])}")

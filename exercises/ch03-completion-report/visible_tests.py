# The completion parsed correctly from JSON.
expect(completion["well"], "OD-003", name="well parsed from JSON")
expect(len(completion["zones"]), 3, name="three perforated zones")

# Net pay = (9710-9650) + (9905-9820) + (10155-10120) = 60 + 85 + 35.
expect(net_pay_ft(completion["zones"]), 180, name="net_pay_ft → 180 ft")

# Shots = 60*6 + 85*12 + 35*6 = 360 + 1020 + 210.
expect(total_perforations(completion["zones"]), 1590, name="total_perforations → 1590 shots")

# The thick, clean, high-perm middle zone carries most of the flow.
split = flow_contribution(completion["zones"])
expect(split["E3.0 Sand"], 72.23, tol={"abs": 0.1},
       name="E3.0 Sand ≈ 72% of flow",
       hint="zone_flow_index = perm_md * thickness / (7.0 + skin); divide each by the total.")

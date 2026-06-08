# ── Both functions exist and return inventory for every well ────────────
expect_true(callable(days_of_inventory) and callable(closest_to_econ),
            name="days_of_inventory and closest_to_econ are functions")
expect_true(set(inventory.keys()) == set(KPIS.well),
            name="inventory has an entry for every well")

# ── The steep-decline well is closest to the economic limit ─────────────
expect_true(closest == "OD-003",
            name="OD-003 (the 27%/mo decliner) is closest to the economic limit",
            hint="closest_to_econ = min(inventory, key=inventory.get).")
expect(inventory["OD-003"], 279, tol={"abs": 25},
       name="OD-003 has ~279 days of inventory",
       hint="t_months = log(econ/last_rate)/log(1-d); days = t_months*30.")
expect_true(inventory["OD-001"] > 3000,
            name="a slow decliner (OD-001) has years of inventory, not weeks")

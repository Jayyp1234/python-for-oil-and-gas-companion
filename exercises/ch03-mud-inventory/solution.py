inventory = {
    "Barite":         {"quantity_sacks": 1200, "unit_weight_lb": 100, "reorder_sacks": 400, "purpose": "Weighting agent"},
    "Bentonite":      {"quantity_sacks":  250, "unit_weight_lb": 100, "reorder_sacks": 300, "purpose": "Viscosifier"},
    "CMC":            {"quantity_sacks":   80, "unit_weight_lb":  55, "reorder_sacks": 100, "purpose": "Fluid loss control"},
    "Caustic Soda":   {"quantity_sacks":   60, "unit_weight_lb":  55, "reorder_sacks":  50, "purpose": "pH control"},
    "Soda Ash":       {"quantity_sacks":   90, "unit_weight_lb":  50, "reorder_sacks":  40, "purpose": "Calcium removal"},
    "KCl":            {"quantity_sacks":  700, "unit_weight_lb": 110, "reorder_sacks": 300, "purpose": "Shale inhibition"},
    "Lignosulfonate": {"quantity_sacks":  120, "unit_weight_lb":  55, "reorder_sacks":  80, "purpose": "Thinner"},
    "Lime":           {"quantity_sacks":  200, "unit_weight_lb":  50, "reorder_sacks":  60, "purpose": "Alkalinity"},
}


def total_weight_lb(inv):
    return sum(item["quantity_sacks"] * item["unit_weight_lb"] for item in inv.values())


def below_reorder(inv):
    return [name for name, item in inv.items() if item["quantity_sacks"] < item["reorder_sacks"]]


def add_shipment(inv, material, sacks):
    inv[material]["quantity_sacks"] += sacks
    return inv[material]["quantity_sacks"]


def use_material(inv, material, sacks):
    available = inv[material]["quantity_sacks"]
    if sacks > available:
        raise ValueError(f"Cannot use {sacks} sacks of {material}: only {available} on location")
    inv[material]["quantity_sacks"] -= sacks
    return inv[material]["quantity_sacks"]


# Formatted inventory report.
print(f"{'Additive':<16}{'Sacks':>8}{'Weight (lb)':>14}")
for name, item in inventory.items():
    weight = item["quantity_sacks"] * item["unit_weight_lb"]
    flag = "  ← reorder" if item["quantity_sacks"] < item["reorder_sacks"] else ""
    print(f"{name:<16}{item['quantity_sacks']:>8,}{weight:>14,}{flag}")
print(f"{'TOTAL':<16}{'':>8}{total_weight_lb(inventory):>14,}")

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
    """Total weight on location, in pounds."""
    # TODO
    pass


def below_reorder(inv):
    """Names of additives whose quantity has fallen below reorder_sacks."""
    # TODO
    pass


def add_shipment(inv, material, sacks):
    """A delivery arrives: increase quantity_sacks; return the new quantity."""
    # TODO
    pass


def use_material(inv, material, sacks):
    """Consume material; return new quantity. Raise ValueError if short."""
    # TODO
    pass


print(f"On location:   {total_weight_lb(inventory):,} lb")
print(f"Need to order: {below_reorder(inventory)}")

import matplotlib.pyplot as plt

formation_tops = {
    "OD-001": {"Benin": 200, "Agbada": 3800, "Akata": 8200, "E3000": 9400},
    "OD-003": {"Benin": 180, "Agbada": 3650, "Akata": 8050, "E3000": 9150},
    "OD-005": {"Benin": 220, "Agbada": 3900, "Akata": 8400, "E3000": 9600},
    "OD-007": {"Benin": 160, "Agbada": 3600, "Akata": 7950},  # never reached E3000
}


def wells_with_formation(db, formation):
    """Names of wells that penetrated the given formation."""
    # TODO
    pass


def average_top_depth(db, formation):
    """Mean top depth across wells that have the formation."""
    # TODO
    pass


def formation_at_depth(db, well, depth_ft):
    """Formation with the deepest top still at/above depth_ft, else None."""
    # TODO
    pass


# TODO: draw the correlation chart (wells on x, depth on y, axis inverted).

print("Agbada penetrated by:", wells_with_formation(formation_tops, "Agbada"))
print("Mean Agbada top:", average_top_depth(formation_tops, "Agbada"))

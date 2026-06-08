import json

# Flat monthly readings (as if parsed from a CSV) - note the months
# arrive out of order.
records = [
    {"well": "OD-001", "month": 2, "oil_bopd": 1460, "water_bwpd": 120},
    {"well": "OD-001", "month": 1, "oil_bopd": 1500, "water_bwpd": 100},
    {"well": "OD-001", "month": 3, "oil_bopd": 1420, "water_bwpd": 150},
    {"well": "OD-003", "month": 1, "oil_bopd": 1200, "water_bwpd": 300},
    {"well": "OD-003", "month": 3, "oil_bopd": 1100, "water_bwpd": 420},
    {"well": "OD-003", "month": 2, "oil_bopd": 1150, "water_bwpd": 360},
    {"well": "OD-005", "month": 1, "oil_bopd":  800, "water_bwpd":  50},
    {"well": "OD-005", "month": 2, "oil_bopd":  790, "water_bwpd":  60},
    {"well": "OD-005", "month": 3, "oil_bopd":  770, "water_bwpd":  75},
]

DAYS_PER_MONTH = 30


def group_by_well(records):
    """Dict of well → list of its records, sorted by month."""
    # TODO
    pass


def well_summary(records):
    """One summary dict per well (averages, cumulatives, latest water cut)."""
    # TODO
    pass


def round_trip_ok(records):
    """True if total oil survives a json.dumps → json.loads round trip."""
    # TODO
    pass


print(group_by_well(records))
print(well_summary(records))
print("Lossless:", round_trip_ok(records))

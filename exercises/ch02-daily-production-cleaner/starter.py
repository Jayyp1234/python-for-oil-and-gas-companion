records = [
    # OD-001 - three clean records
    "OD-001, 2026-04-01, 1842, 1100",
    "OD-001, 2026-04-02, 1810, 1150",
    "OD-001, 2026-04-03, 1780, 1200",
    # OD-002 - one record is missing the water rate
    "OD-002, 2026-04-01, 965, 2100",
    "OD-002, 2026-04-02, 950",                 # missing water
    "OD-002, 2026-04-03, 940, 2050",
    # OD-003 - bad oil rate, negative oil
    "OD-003, 2026-04-01, N/A, 1800",            # bad oil
    "OD-003, 2026-04-02, 720, 1850",
    "OD-003, 2026-04-03, -50, 1900",            # negative oil - non-physical
    # OD-004 - every record is bad in some way
    "OD-004, 2026-04-01, typo, 800",            # bad oil
    "OD-004, 2026-04-02, 1200",                 # missing water
    "OD-004, 2026-04-03, -100, 850",            # negative oil
    # OD-005 - three clean records
    "OD-005, 2026-04-01, 2200,  890",
    "OD-005, 2026-04-02, 2180,  920",
    "OD-005, 2026-04-03, 2150,  950",
]


def parse_record(record):
    """
    Parse one comma-separated production record.

    Return a dict with keys 'well', 'date', 'oil_bopd', 'water_bwpd'
    on success, or None when the record is missing fields, has
    non-numeric numbers, or reports a negative oil rate.
    """
    # TODO: split, convert, validate. Catch IndexError + ValueError.
    pass


def summarise(records):
    """
    Parse every record. Return a dict mapping well-name → {n_records,
    mean_oil, total_oil}. Omit wells with zero valid records.
    """
    # TODO
    pass


report = summarise(records)
for well, stats in sorted(report.items()):
    print(f"{well}: n={stats['n_records']}, "
          f"mean={stats['mean_oil']:.1f} bopd, "
          f"total={stats['total_oil']:.0f} bopd")

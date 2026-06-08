records = [
    "OD-001, 2026-04-01, 1842, 1100",
    "OD-001, 2026-04-02, 1810, 1150",
    "OD-001, 2026-04-03, 1780, 1200",
    "OD-002, 2026-04-01, 965, 2100",
    "OD-002, 2026-04-02, 950",
    "OD-002, 2026-04-03, 940, 2050",
    "OD-003, 2026-04-01, N/A, 1800",
    "OD-003, 2026-04-02, 720, 1850",
    "OD-003, 2026-04-03, -50, 1900",
    "OD-004, 2026-04-01, typo, 800",
    "OD-004, 2026-04-02, 1200",
    "OD-004, 2026-04-03, -100, 850",
    "OD-005, 2026-04-01, 2200,  890",
    "OD-005, 2026-04-02, 2180,  920",
    "OD-005, 2026-04-03, 2150,  950",
]


def parse_record(record):
    try:
        parts = record.split(",")
        well       =        parts[0].strip()
        date       =        parts[1].strip()
        oil_bopd   = float(parts[2].strip())
        water_bwpd = float(parts[3].strip())
    except (IndexError, ValueError):
        return None

    # Sensor sanity: a negative oil rate is non-physical.
    if oil_bopd < 0:
        return None

    return {
        "well": well,
        "date": date,
        "oil_bopd": oil_bopd,
        "water_bwpd": water_bwpd,
    }


def summarise(records):
    # Bucket valid records by well.
    by_well = {}
    for r in records:
        parsed = parse_record(r)
        if parsed is None:
            continue
        by_well.setdefault(parsed["well"], []).append(parsed["oil_bopd"])

    # Compute aggregates. Wells with zero valid records are simply absent
    # from `by_well`, so they're naturally omitted from the output.
    return {
        well: {
            "n_records": len(rates),
            "mean_oil":  sum(rates) / len(rates),
            "total_oil": sum(rates),
        }
        for well, rates in by_well.items()
    }


report = summarise(records)
for well, stats in sorted(report.items()):
    print(
        f"{well}: n={stats['n_records']}, "
        f"mean={stats['mean_oil']:.1f} bopd, "
        f"total={stats['total_oil']:.0f} bopd"
    )

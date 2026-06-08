# Independent reference: compute the expected report from the same records
# without using the user's summarise().
def _expected(records):
    out = {}
    for r in records:
        parts = [p.strip() for p in r.split(",")]
        if len(parts) < 4:
            continue
        try:
            oil = float(parts[2])
        except ValueError:
            continue
        if oil < 0:
            continue
        try:
            float(parts[3])     # water must also parse, even if we don't aggregate it
        except ValueError:
            continue
        out.setdefault(parts[0], []).append(oil)
    return {
        well: {"n_records": len(rs), "mean_oil": sum(rs)/len(rs), "total_oil": sum(rs)}
        for well, rs in out.items()
    }


_ref = _expected(records)

# Every well in the user report must exactly match the reference (n, mean, total).
for well, expected_stats in _ref.items():
    user_stats = report.get(well)
    expect_true(user_stats is not None, name=f"{well}: present in report")
    expect(user_stats["n_records"], expected_stats["n_records"],
           name=f"{well}: n_records")
    expect(user_stats["mean_oil"], expected_stats["mean_oil"], tol={"abs": 1e-6},
           name=f"{well}: mean_oil")
    expect(user_stats["total_oil"], expected_stats["total_oil"], tol={"abs": 1e-6},
           name=f"{well}: total_oil")

# Spot-check the headline numbers so a regression is obvious.
expect(report["OD-001"]["n_records"], 3, name="OD-001 has 3 valid records")
expect(report["OD-002"]["n_records"], 2, name="OD-002 has 2 valid records")
expect(report["OD-003"]["n_records"], 1, name="OD-003 has 1 valid record")
expect("OD-004" not in report, True, name="OD-004 absent from report")
expect(report["OD-005"]["total_oil"], 6530.0, tol={"abs": 1e-6},
       name="OD-005 total = 2200+2180+2150 = 6530")

# parse_record must NOT mutate / crash on garbage input.
for bad in ["", ",,,", "OD-X", "OD-X, 2026-04-01"]:
    result = parse_record(bad)
    expect(result, None, name=f"parse_record({bad!r}) → None (no crash)",
           hint="Catch IndexError + ValueError; never let an exception leak out.")

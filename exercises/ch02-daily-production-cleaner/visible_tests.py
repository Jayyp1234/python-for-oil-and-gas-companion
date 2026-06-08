# 1. parse_record - clean record returns the right dict
clean = parse_record("OD-001, 2026-04-01, 1842, 1100")
expect_true(isinstance(clean, dict), name="parse_record returns dict on clean input")
expect(clean.get("well"),       "OD-001",     name="parse: well")
expect(clean.get("date"),       "2026-04-01", name="parse: date")
expect(clean.get("oil_bopd"),   1842.0,       tol={"abs": 1e-9}, name="parse: oil_bopd")
expect(clean.get("water_bwpd"), 1100.0,       tol={"abs": 1e-9}, name="parse: water_bwpd")

# 2. parse_record - missing field returns None (not crash)
expect(parse_record("OD-002, 2026-04-02, 950"), None,
       name="missing field → None",
       hint="Catch IndexError when parts[3] doesn't exist.")

# 3. parse_record - non-numeric oil rate returns None
expect(parse_record("OD-003, 2026-04-01, N/A, 1800"), None,
       name="non-numeric oil → None",
       hint="float('N/A') raises ValueError; catch it.")

# 4. parse_record - negative oil rate returns None
expect(parse_record("OD-003, 2026-04-03, -50, 1900"), None,
       name="negative oil → None",
       hint="A negative rate is a sensor error; reject it.")

# 5. summarise - overall shape and the omit rule
report_ = summarise(records)
expect_true(isinstance(report_, dict), name="summarise returns a dict")
expect(set(report_.keys()), {"OD-001", "OD-002", "OD-003", "OD-005"},
       name="OD-004 is omitted (zero valid records)",
       hint="Wells with no valid records must NOT appear in the report.")

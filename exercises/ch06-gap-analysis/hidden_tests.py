gaps = find_production_gaps(prod, "well_id", "date")
_by = {r["well_id"]: r for _, r in gaps.iterrows()}

# OD-002: March + April missing.
expect(_by["OD-002"]["gap_end"], pd.Timestamp("2023-04-01"), name="OD-002 gap ends 2023-04")

# OD-003: single missing month (March), 1-month gap.
expect(int(_by["OD-003"]["gap_months"]), 1, name="OD-003 has a 1-month gap")
expect(_by["OD-003"]["gap_start"], pd.Timestamp("2023-03-01"), name="OD-003 gap is 2023-03")
expect(_by["OD-003"]["gap_end"], pd.Timestamp("2023-03-01"), name="single-month gap start == end")

# Columns are exactly what was asked for.
expect(list(gaps.columns), ["well_id", "gap_start", "gap_end", "gap_months"],
       name="gap DataFrame has the right columns")

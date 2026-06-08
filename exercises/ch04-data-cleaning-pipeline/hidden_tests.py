import math

# Non-mutation: the original raw must still hold the bad values.
expect(float(raw["oil_bopd"].iloc[6]), 12500.0, tol={"abs": 1e-9},
       name="raw still contains the original 12,500 (function must NOT mutate)")
expect(float(raw["oil_bopd"].iloc[8]), -50.0, tol={"abs": 1e-9},
       name="raw still contains the original -50 (function must NOT mutate)")

# OD-002 month 2 was NaN; flanked by 965 and 940 → linear interp ≈ 952.5
od002 = clean[clean["well"] == "OD-002"].sort_values("date").reset_index(drop=True)
expect(float(od002["oil_bopd"].iloc[1]), 952.5, tol={"abs": 1e-6},
       name="OD-002 month 2 interpolated to 952.5",
       hint="Linear interp between 965 (month 1) and 940 (month 3) → 952.5.")

# OD-005 month 2 was NaN; flanked by 2210 and 2085 → linear interp = 2147.5
od005 = clean[clean["well"] == "OD-005"].sort_values("date").reset_index(drop=True)
expect(float(od005["oil_bopd"].iloc[1]), 2147.5, tol={"abs": 1e-6},
       name="OD-005 month 2 interpolated to 2147.5")

# Water cut sanity: every NON-NaN row should fall in (0, 100). Some rows
# may legitimately remain NaN - OD-003 had bad data on both ends, and
# linear interpolation with limit=2 only fills *between* known values, not
# at boundaries. That's the expected behaviour for this exercise.
import math
filled_rows = 0
for i, wc in enumerate(clean["water_cut_pct"]):
    val = float(wc)
    if math.isnan(val):
        continue
    filled_rows += 1
    expect_true(0 < val < 100,
                name=f"row {i}: water_cut_pct in (0, 100)",
                hint="oil + water = total_liquid; water_cut = water / total_liquid * 100.")
expect_true(filled_rows >= 9,
            name="at least 9 of 12 rows have a valid water_cut_pct",
            hint="OD-001 (3) + OD-002 month 2 interp (3) + OD-005 month 2 interp (3) = 9.")

# Derived total_liquid_bpd is consistent with oil + water on every row.
import numpy as np
expect_true(np.allclose(
    clean["total_liquid_bpd"].astype(float),
    clean["oil_bopd"].astype(float) + clean["water_bwpd"].astype(float),
    equal_nan=True,
), name="total_liquid_bpd = oil_bopd + water_bwpd on every row")

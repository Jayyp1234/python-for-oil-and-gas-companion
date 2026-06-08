import pandas as pd

report = quality_report(CSV_TEXT)
expect(report["n_records"], 5, name="five records loaded")
expect(report["date_columns"], ["date"], name="exactly one date column detected")
expect(report["missing_after"], 0, name="report confirms zero missing after fill")

clean = load_production(CSV_TEXT)
# Month 3 water (missing) filled from month 2 (110); month 4 fwhp from month 3 (2150).
expect(float(clean.iloc[2]["water_bwpd"]), 110.0, name="water forward-filled to 110")
expect(float(clean.iloc[3]["fwhp_psi"]), 2150.0, name="fwhp forward-filled to 2150")

# Untouched values stay put.
expect(float(clean.iloc[0]["oil_bopd"]), 1500.0, name="first reading unchanged")
expect(float(clean.iloc[4]["water_bwpd"]), 150.0, name="last reading unchanged")

import pandas as pd

clean = load_production(CSV_TEXT)

# The date column is a real datetime, not a string.
expect_true(str(clean["date"].dtype).startswith("datetime"),
            name="date column parsed to datetime",
            hint="pd.to_datetime(df[col]) for columns whose name contains 'date'.")

# Forward-fill closed every gap.
expect(int(clean.isna().sum().sum()), 0, name="no missing values after forward-fill")

# Month 2's missing oil was filled from month 1 (1500).
expect(float(clean.iloc[1]["oil_bopd"]), 1500.0,
       name="missing oil forward-filled to 1500",
       hint="df.ffill() carries the previous row's value forward.")

# Three cells were missing in the raw export.
expect(quality_report(CSV_TEXT)["missing_before"], 3, name="quality report counts 3 gaps")

out = standardize_log_units(df, units, "oilfield")

# 1000 m -> ft, 2000 m -> ft.
expect(float(out["DEPTH"].iloc[0]), 3280.8399, tol={"abs": 1e-2}, name="1000 m -> 3280.84 ft")
# 2400 kg/m3 -> 2.4 g/cc.
expect(float(out["RHOB"].iloc[0]), 2.4, tol={"abs": 1e-6}, name="2400 kg/m3 -> 2.40 g/cc")
# 18 pct -> 0.18 frac.
expect(float(out["NPHI"].iloc[0]), 0.18, tol={"abs": 1e-6}, name="18 pct -> 0.18 frac")
# 60 degC -> 140 degF.
expect(float(out["TEMP"].iloc[0]), 140.0, tol={"abs": 1e-6}, name="60 degC -> 140 degF")

# Original frame untouched.
expect(float(df["RHOB"].iloc[0]), 2400.0, name="standardize_log_units works on a copy")

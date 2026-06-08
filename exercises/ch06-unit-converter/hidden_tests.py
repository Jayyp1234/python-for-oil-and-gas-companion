out = standardize_log_units(df, units, "oilfield")

# Second row converts too.
expect(float(out["DEPTH"].iloc[1]), 6561.6798, tol={"abs": 1e-2}, name="2000 m -> 6561.68 ft")
expect(float(out["TEMP"].iloc[1]), 176.0, tol={"abs": 1e-6}, name="80 degC -> 176 degF")
expect(float(out["RHOB"].iloc[1]), 2.5, tol={"abs": 1e-6}, name="2500 kg/m3 -> 2.5 g/cc")

# Converting the metric df to target="metric" is a no-op (already in target unit).
same = standardize_log_units(df, units, "metric")
expect(float(same["DEPTH"].iloc[0]), 1000.0, name="metric->metric leaves depth unchanged")
expect(float(same["TEMP"].iloc[0]), 60.0, name="metric->metric leaves temp unchanged")

# Oilfield -> metric direction works too.
of = pd.DataFrame({"D": [3280.8399], "T": [140.0]})
of_units = {"D": "ft", "T": "degF"}
m = standardize_log_units(of, of_units, "metric")
expect(float(m["D"].iloc[0]), 1000.0, tol={"abs": 1e-2}, name="3280.84 ft -> 1000 m")
expect(float(m["T"].iloc[0]), 60.0, tol={"abs": 1e-6}, name="140 degF -> 60 degC")

df, summary = las_to_analysis_ready(LAS_TEXT)

# SP is 60% null -> dropped.
expect_true("SP" in summary["curves_dropped"], name="SP dropped (>50% null)")
expect_true("SP" not in df.columns, name="SP not in the cleaned frame")

# Depth converted to metres: 9200 ft * 0.3048.
expect(float(df["DEPTH_M"].iloc[0]), 2804.16, tol={"abs": 1e-2},
       name="DEPTH_M = DEPTH_FT * 0.3048")

# Five curves came in (GR, RT, RHOB, NPHI, SP).
expect(summary["n_curves_in"], 5, name="five curves read from the LAS")

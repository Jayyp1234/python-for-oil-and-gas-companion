df, summary = las_to_analysis_ready(LAS_TEXT)

# After dropping SP, the remaining gaps were RT (1) + NPHI (2) = 3 fills.
expect(summary["n_interpolated"], 3, name="3 short gaps interpolated (after SP drop)")

# Those interior gaps are now filled.
expect(int(df["NPHI"].isna().sum()), 0, name="NPHI interior gap filled")
expect(int(df["RT"].isna().sum()), 0, name="RT gap filled")

# RT gap at 9201.5 sits between 20.0 and 25.0 -> linear fill 22.5.
_rt = df[df["DEPTH_FT"] == 9201.5].iloc[0]
expect(float(_rt["RT"]), 22.5, tol={"abs": 1e-6}, name="RT interpolated to 22.5")

# Shape + depth column intact.
expect(summary["n_rows"], 10, name="10 depth samples retained")
expect_true("DEPTH_FT" in df.columns and "DEPTH_M" in df.columns,
            name="depth columns present")

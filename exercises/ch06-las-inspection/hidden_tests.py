las = lasio.read(io.StringIO(LAS_TEXT))

info = header_info(las)
expect(info["step_ft"], 0.5, tol={"abs": 0.001}, name="step size 0.5 ft")

mnem = curve_mnemonics(las)
expect_true(mnem[0] in ("DEPT", "DEPTH"), name="depth is the first curve")

# lasio mapped the single -999.25 to NaN, so RT has exactly one null and its
# stats skip it - this is the whole reason you let lasio handle nulls.
df = las.df()
expect(int(df["RT"].isna().sum()), 1, name="the -999.25 became one NaN in RT",
       hint="lasio replaces the NULL value with NaN automatically in las.df().")

stats = curve_stats(las)
# RHOB mean over all 12 samples = 28.99 / 12.
expect(stats["RHOB"]["mean"], 2.4158, tol={"abs": 0.001}, name="RHOB mean")
# Shale GR peaks high (96) and clean sand reads low (38).
expect(stats["GR"]["max"], 96.0, tol={"abs": 0.01}, name="GR max (shale) = 96")
expect(stats["GR"]["min"], 38.0, tol={"abs": 0.01}, name="GR min (clean sand) = 38")
# RT stats must exclude the null: min of the 11 valid readings is 1.8, not -999.25.
expect(stats["RT"]["min"], 1.8, tol={"abs": 0.01},
       name="RT min skips the null (1.8, not -999.25)")

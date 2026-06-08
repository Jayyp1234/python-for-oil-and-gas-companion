las = lasio.read(io.StringIO(LAS_TEXT))

info = header_info(las)
expect(info["well"], "OD-007", name="well name from header")
expect(info["field"], "OML 58", name="field name from header")
expect(info["start_ft"], 9000.0, tol={"abs": 0.01}, name="start depth")
expect(info["stop_ft"], 9005.5, tol={"abs": 0.01}, name="stop depth")

# Depth curve plus the four log curves.
mnem = curve_mnemonics(las)
expect_true("GR" in mnem and "RT" in mnem and "RHOB" in mnem and "NPHI" in mnem,
            name="GR, RT, RHOB, NPHI all present",
            hint="[c.mnemonic for c in las.curves] - includes the DEPT curve too.")

# GR mean over the 12 samples = 855 / 12.
stats = curve_stats(las)
expect(stats["GR"]["mean"], 71.25, tol={"abs": 0.01},
       name="GR mean = 71.25 gAPI")

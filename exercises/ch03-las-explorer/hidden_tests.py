summary = las_summary(SAMPLE_LAS)
stats = summary["stats"]

# GR data (after excluding the null sentinel at row 4): 35.20, 36.10, 37.00, 38.50
gr = stats["GR"]
expect(gr["n_null"], 1, name="GR has 1 null reading")
expect(gr["min"],  35.20, tol={"abs": 1e-9}, name="GR min")
expect(gr["max"],  38.50, tol={"abs": 1e-9}, name="GR max")
expect(gr["mean"], (35.20 + 36.10 + 37.00 + 38.50) / 4, tol={"abs": 1e-9},
       name="GR mean (excludes null sentinel)")

# RT data (after excluding null at row 2): 44.50, 45.20, 46.10, 47.00
rt = stats["RT"]
expect(rt["n_null"], 1, name="RT has 1 null reading")
expect(rt["min"],  44.50, tol={"abs": 1e-9}, name="RT min")
expect(rt["max"],  47.00, tol={"abs": 1e-9}, name="RT max")
expect(rt["mean"], (44.50 + 45.20 + 46.10 + 47.00) / 4, tol={"abs": 1e-9},
       name="RT mean (excludes null sentinel)")

# stats keys are exactly the curves list
expect(set(stats.keys()), set(summary["curves"]), name="stats covers every curve")

# All-null curve handling: a synthetic LAS with every value as the null sentinel
ALL_NULL = """~WELL INFORMATION
NULL.   -999.25 : NULL
WELL.   X       : WELL NAME
FLD.    Y       : FIELD
STRT.FT 0       : START
STOP.FT 1       : STOP
STEP.FT 1       : STEP

~CURVE INFORMATION
DEPT.FT       : 1 DEPTH
GR.GAPI       : 2 GR

~A   DEPTH      GR
   0.0  -999.25
   1.0  -999.25
"""
all_null = las_summary(ALL_NULL)
expect(all_null["stats"]["GR"]["n_null"], 2, name="all-null curve counts 2 nulls")
expect(all_null["stats"]["GR"]["mean"], None,
       name="mean is None when every reading is null",
       hint="When non_null is empty, return None for min / max / mean.")

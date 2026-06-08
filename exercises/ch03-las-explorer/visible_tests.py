summary = las_summary(SAMPLE_LAS)

# Header values
expect(summary["well"],       "Oso-Deep 003", name="well name")
expect(summary["field"],      "OML 58",       name="field")
expect(summary["start_ft"],   9000.0, tol={"abs": 1e-9}, name="start_ft")
expect(summary["stop_ft"],    9004.0, tol={"abs": 1e-9}, name="stop_ft")
expect(summary["step_ft"],    1.0,    tol={"abs": 1e-9}, name="step_ft")
expect(summary["null_value"], -999.25, tol={"abs": 1e-9}, name="null_value")

# Curve order - DEPT excluded
expect(summary["curves"], ["GR", "RT"],
       name="curves list excludes DEPTH",
       hint="Strip out 'DEPT' or 'DEPTH'; everything else stays in declaration order.")

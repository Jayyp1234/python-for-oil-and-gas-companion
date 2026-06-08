import numpy as np
import pandas as pd

# ── Shape & type anchors ────────────────────────────────────────────────
expect_true(callable(stick_slip_severity),
            name="stick_slip_severity is a function")
expect_true(isinstance(severity, pd.Series) and len(severity) == len(well),
            name="severity is a pandas.Series the same length as the well",
            hint="Return tq.rolling(window) CV as a Series; do not drop rows.")

# Severity is a 0-to-1 index: clipped above at 1.0, never negative.
expect_true(severity.max() <= 1.0 and severity.dropna().min() >= 0.0,
            name="severity is clipped to [0, 1]",
            hint="Apply .clip(0, 1) to the coefficient of variation.")

# ── Magnitude anchors (from running the reference solution) ─────────────
expect(max_severity, 0.4916, tol={"abs": 0.02},
       name="peak severity ~0.49 inside the stick-slip zone",
       hint="max of the rolling torque CV (std/mean), clipped to 1.")

expect(reduction["rop_severe"], 24.02, tol={"rel": 0.05},
       name="mean ROP in severe stick-slip ~24 ft/hr",
       hint="ROP is depressed by 18 ft/hr inside the dysfunction zone.")
expect(reduction["rop_mild"], 39.90, tol={"rel": 0.05},
       name="mean ROP in calm rock ~40 ft/hr",
       hint="Outside the zone the baseline ROP is ~40 ft/hr.")

# ── The headline result: severe stick-slip costs real penetration rate ──
expect(reduction_pct, 39.79, tol={"abs": 2.0},
       name="severe stick-slip cuts ROP by ~40%",
       hint="reduction_pct = 100 * (1 - rop_severe / rop_mild).")
expect_true(reduction_pct > 0,
            name="severe stick-slip reduces ROP (positive % loss)",
            hint="Severe rows must drill slower than mild rows.")

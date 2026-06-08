# ── The validator exists ────────────────────────────────────────────────
expect_true(callable(validate_payload), name="validate_payload is a function")

# ── A clean payload passes ─────────────────────────────────────────────
expect_true(validate_payload({"GR": 55, "RHOB": 2.35, "NPHI": 0.22, "RT": 18.0}) == [],
            name="a valid log payload produces no errors")

# ── The unit mix-up gets a SPECIFIC diagnosis, not a generic one ────────
_u = validate_payload({"GR": 55, "RHOB": 2350, "NPHI": 0.22, "RT": 18.0})
expect_true(len(_u) == 1 and "unit" in _u[0].lower(),
            name="RHOB=2350 yields a specific unit-mix-up error",
            hint="When RHOB is in [1500, 3100], append a message containing 'unit'.")

# ── A genuine out-of-range value is NOT mislabelled as a unit error ─────
_o = validate_payload({"GR": 55, "RHOB": 5.0, "NPHI": 0.22, "RT": 18.0})
expect_true(len(_o) == 1 and "unit" not in _o[0].lower(),
            name="RHOB=5.0 is a generic out-of-range error, not a unit error")

# ── Nulls and missing curves still caught ──────────────────────────────
expect_true(any("null" in e.lower() for e in validate_payload({"GR": 55, "RHOB": -999, "NPHI": 0.22, "RT": 18.0})),
            name="RHOB=-999 is caught as a null sentinel")
expect_true(any("missing" in e.lower() for e in validate_payload({"GR": 55, "RHOB": 2.35})),
            name="missing curves are reported")

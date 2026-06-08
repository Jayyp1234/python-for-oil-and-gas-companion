# ── (a) The unit rule fires ACROSS the kg/m3 band, not just at 2350 ─────
# A solution hardcoded to the one visible value (2350) fails on other kg/m3 values.
for _v in (1500, 1900, 2650, 3100):
    _e = validate_payload({"GR": 60, "RHOB": _v, "NPHI": 0.2, "RT": 20.0})
    expect_true(len(_e) == 1 and "unit" in _e[0].lower(),
                name=f"RHOB={_v} (kg/m3 band) gets the specific unit-mix-up error")

# ── (b) Just OUTSIDE the band is generic out-of-range, never a unit error ──
for _v in (1499, 3101, 5.0, 0.5):
    _e = validate_payload({"GR": 60, "RHOB": _v, "NPHI": 0.2, "RT": 20.0})
    expect_true(len(_e) == 1 and "unit" not in _e[0].lower(),
                name=f"RHOB={_v} (outside the kg/m3 band) is a generic range error, not a unit error")

# ── (c) The validator RESPONDS to the whole payload (not a constant) ────
expect_true(validate_payload({"GR": 60, "RHOB": 2.4, "NPHI": 0.2, "RT": 20.0}) == [],
            name="another clean payload still passes (validator reads the input)")
_multi = validate_payload({"GR": 999, "RHOB": -999, "NPHI": 0.2})   # bad GR + null RHOB + missing RT
expect_true(len(_multi) == 3,
            name="three independent faults yield three errors (per-curve validation)")

# ── (d) A bool must not sneak through as numeric ────────────────────────
_b = validate_payload({"GR": True, "RHOB": 2.35, "NPHI": 0.22, "RT": 18.0})
expect_true(any("numeric" in e.lower() for e in _b),
            name="a boolean GR is rejected as non-numeric (bool is not a valid reading)")

# ── (e) BOTH null sentinels are caught (-999 and -999.25) ───────────────
_n = validate_payload({"GR": 55, "RHOB": -999.25, "NPHI": 0.22, "RT": 18.0})
expect_true(any("null" in e.lower() for e in _n),
            name="RHOB=-999.25 (the LAS null) is also caught as a null sentinel")

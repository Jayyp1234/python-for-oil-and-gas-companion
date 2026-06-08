
CURVES = ("GR", "RHOB", "NPHI", "RT")
RANGES = {"GR": (0, 250), "RHOB": (1.5, 3.1), "NPHI": (-0.05, 0.7), "RT": (0.1, 5000)}


def validate_payload(payload):
    """Return a list of error strings for an untrusted log payload (empty if clean)."""
    errors = []
    # TODO: for c in CURVES:
    # TODO:     if c not in payload: errors.append(f"missing curve: {c}"); continue
    # TODO:     v = payload[c]
    # TODO:     if isinstance(v, bool) or not isinstance(v, (int, float)): errors.append(...); continue
    # TODO:     if v in (-999, -999.25): errors.append(...); continue
    # TODO:     if c == "RHOB" and 1500 <= v <= 3100: errors.append("...unit...mix-up"); continue
    # TODO:     lo, hi = RANGES[c]
    # TODO:     if not (lo <= v <= hi): errors.append(f"{c}={v} out of physical range [{lo}, {hi}]")
    return errors


print(validate_payload({"GR": 55, "RHOB": 2350, "NPHI": 0.22, "RT": 18.0}))

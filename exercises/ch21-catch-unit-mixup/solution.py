
CURVES = ("GR", "RHOB", "NPHI", "RT")
RANGES = {"GR": (0, 250), "RHOB": (1.5, 3.1), "NPHI": (-0.05, 0.7), "RT": (0.1, 5000)}


def validate_payload(payload):
    """Return a list of error strings for an untrusted log payload (empty if clean)."""
    errors = []
    for c in CURVES:
        if c not in payload:
            errors.append(f"missing curve: {c}"); continue
        v = payload[c]
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            errors.append(f"{c} is not numeric"); continue
        if v in (-999, -999.25):
            errors.append(f"{c} is a null sentinel (-999)"); continue
        if c == "RHOB" and 1500 <= v <= 3100:
            errors.append(f"RHOB={v} looks like kg/m3 -- likely a g/cm3 unit mix-up"); continue
        lo, hi = RANGES[c]
        if not (lo <= v <= hi):
            errors.append(f"{c}={v} out of physical range [{lo}, {hi}]")
    return errors


print("RHOB=2350:", validate_payload({"GR": 55, "RHOB": 2350, "NPHI": 0.22, "RT": 18.0}))
print("RHOB=5.0 :", validate_payload({"GR": 55, "RHOB": 5.0, "NPHI": 0.22, "RT": 18.0}))
print("valid    :", validate_payload({"GR": 55, "RHOB": 2.35, "NPHI": 0.22, "RT": 18.0}))

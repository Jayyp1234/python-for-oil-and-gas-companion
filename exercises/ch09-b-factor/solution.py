import numpy as np
from scipy.optimize import curve_fit


# ── Embedded Arps hyperbolic rate law (do not edit) ──────────────────────
def arps_hyperbolic(t, qi, Di, b):
    return qi / (1.0 + b * Di * t) ** (1.0 / b)


# ── OD-001 (OML 58): first 12 months of oil rate, bopd, t = 0..11 ────────
Q12 = [1800, 1650, 1520, 1400, 1295, 1200, 1110, 1030, 958, 892, 832, 778]
T = np.arange(len(Q12), dtype=float)


def fit_b(t, q):
    """Fit arps_hyperbolic and return ONLY the fitted b-factor."""
    t = np.asarray(t, dtype=float)
    q = np.asarray(q, dtype=float)
    popt, _ = curve_fit(
        arps_hyperbolic, t, q,
        p0=[2000.0, 0.1, 0.5],
        bounds=([0.0, 0.0, 1e-6], [1e5, 5.0, 1.0]),
        maxfev=10000,
    )
    return float(popt[2])


def classify_b(b):
    """One-line interpretation of a b-factor (see the table in the prompt)."""
    b = float(b)
    if b < 0.3:
        return "exponential-like"
    if b < 0.7:
        return "typical conventional"
    if b < 1.0:
        return "hyperbolic/unconventional"
    return "invalid: EUR diverges"


b_od001 = fit_b(T, Q12)
verdict = classify_b(b_od001)

print("OD-001 b-factor:", b_od001)
print("verdict:", verdict)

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
    # TODO: popt, _ = curve_fit(arps_hyperbolic, t, q, p0=[2000, 0.1, 0.5],
    #                           bounds=([0, 0, 1e-6], [1e5, 5, 1]))
    # TODO: return float(popt[2])  # b is the third parameter
    pass


def classify_b(b):
    """One-line interpretation of a b-factor (see the table in the prompt)."""
    # TODO: b < 0.3            -> 'exponential-like'
    # TODO: 0.3 <= b < 0.7     -> 'typical conventional'
    # TODO: 0.7 <= b < 1.0     -> 'hyperbolic/unconventional'
    # TODO: b >= 1.0           -> 'invalid: EUR diverges'
    pass


b_od001 = None   # TODO: fit_b(T, Q12)
verdict = None   # TODO: classify_b(b_od001)

print("OD-001 b-factor:", b_od001)
print("verdict:", verdict)

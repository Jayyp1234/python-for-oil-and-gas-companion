import numpy as np
from scipy.optimize import curve_fit


# ── Embedded Arps decline laws + EUR closed forms (do not edit) ──────────
def arps_exponential(t, qi, Di):
    return qi * np.exp(-Di * t)


def arps_hyperbolic(t, qi, Di, b):
    return qi / (1.0 + b * Di * t) ** (1.0 / b)


def eur_exponential(qi, Di, q_abandon):
    if qi <= q_abandon:
        return 0.0
    return (qi - q_abandon) / Di


def eur_hyperbolic(qi, Di, b, q_abandon):
    if qi <= q_abandon or b >= 1:
        return float("nan")
    return (qi ** b / (Di * (1.0 - b))) * (qi ** (1.0 - b) - q_abandon ** (1.0 - b))


# Rates are bopd (bbl/DAY); t and Di are per-MONTH. The Arps EUR closed forms
# return bopd*months, so multiply by DAYS_PER_MONTH to report a volume in bbl.
DAYS_PER_MONTH = 30.44

# ── OD-001 (OML 58): first 12 months of oil rate, bopd, at t = 0..11 ─────
Q12 = [1800, 1650, 1520, 1400, 1295, 1200, 1110, 1030, 958, 892, 832, 778]
T = np.arange(12)


def fit_exponential(t, q):
    """Fit arps_exponential -> (qi_bopd, di_per_month)."""
    # TODO: popt, _ = curve_fit(arps_exponential, t, q, p0=[2000, 0.1])
    # TODO: return float(qi), float(Di)
    pass


def fit_hyperbolic(t, q):
    """Fit arps_hyperbolic -> (qi_bopd, di_per_month, b_factor), b in (0,1)."""
    # TODO: curve_fit(arps_hyperbolic, t, q, p0=[2000, 0.1, 0.5],
    #                 bounds=([0, 0, 1e-6], [1e5, 5, 1]))
    # TODO: return float(qi), float(Di), float(b)
    pass


def rmse(model_q, q):
    """Root-mean-square error between modelled and observed rates."""
    # TODO: return float(np.sqrt(np.mean((np.asarray(model_q) - np.asarray(q)) ** 2)))
    pass


def compare(t, q, q_abandon_bopd=25):
    """Fit both models; return dict rmse_exp, rmse_hyp, eur_exp_bbl, eur_hyp_bbl."""
    # TODO: fit both, build model rate vectors, compute rmse of each (unscaled),
    #       then EUR of each via eur_exponential / eur_hyperbolic. eur_* return
    #       bopd*months, so * DAYS_PER_MONTH to report each EUR as a volume in bbl.
    pass


result = None  # TODO: compare(T, Q12)

print("compare result:", result)

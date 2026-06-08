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
    popt, _ = curve_fit(arps_exponential, t, q, p0=[2000, 0.1])
    qi_bopd, di_per_month = popt
    return float(qi_bopd), float(di_per_month)


def fit_hyperbolic(t, q):
    """Fit arps_hyperbolic -> (qi_bopd, di_per_month, b_factor), b in (0,1)."""
    popt, _ = curve_fit(
        arps_hyperbolic, t, q,
        p0=[2000, 0.1, 0.5],
        bounds=([0, 0, 1e-6], [1e5, 5, 1]),
    )
    qi_bopd, di_per_month, b_factor = popt
    return float(qi_bopd), float(di_per_month), float(b_factor)


def rmse(model_q, q):
    """Root-mean-square error between modelled and observed rates."""
    model_q = np.asarray(model_q, dtype=float)
    q = np.asarray(q, dtype=float)
    return float(np.sqrt(np.mean((model_q - q) ** 2)))


def compare(t, q, q_abandon_bopd=25):
    """Fit both models; return dict rmse_exp, rmse_hyp, eur_exp_bbl, eur_hyp_bbl."""
    t = np.asarray(t, dtype=float)
    q = np.asarray(q, dtype=float)

    qi_e, di_e = fit_exponential(t, q)
    qi_h, di_h, b_h = fit_hyperbolic(t, q)

    rmse_exp = rmse(arps_exponential(t, qi_e, di_e), q)
    rmse_hyp = rmse(arps_hyperbolic(t, qi_h, di_h, b_h), q)

    # eur_* return bopd*months; * DAYS_PER_MONTH gives a volume in bbl.
    eur_exp_bbl = float(eur_exponential(qi_e, di_e, q_abandon_bopd)) * DAYS_PER_MONTH
    eur_hyp_bbl = float(eur_hyperbolic(qi_h, di_h, b_h, q_abandon_bopd)) * DAYS_PER_MONTH

    return {
        "rmse_exp": rmse_exp,
        "rmse_hyp": rmse_hyp,
        "eur_exp_bbl": eur_exp_bbl,
        "eur_hyp_bbl": eur_hyp_bbl,
    }


result = compare(T, Q12)

print("compare result:", result)

import numpy as np
from scipy.optimize import curve_fit


# ── Embedded Arps decline functions (do not edit) ────────────────────────
def arps_hyperbolic(t, qi, Di, b):
    return qi / (1.0 + b * Di * t) ** (1.0 / b)


def eur_hyperbolic(qi, Di, b, q_abandon):
    if qi <= q_abandon or b >= 1:
        return float("nan")
    return (qi ** b / (Di * (1.0 - b))) * (qi ** (1.0 - b) - q_abandon ** (1.0 - b))


# ── OML 58 well OD-014: noise-free 60-month synthetic from known truth ────
DAYS_PER_MONTH = 30.44  # rates are bopd, t/Di are per-month -> EUR to bbl

TRUE_QI_BOPD = 2000.0
TRUE_DI_PER_MONTH = 0.12
TRUE_B_FACTOR = 0.70
Q_ABANDON_BOPD = 20.0

t_months = np.arange(60)
q_bopd = arps_hyperbolic(t_months, TRUE_QI_BOPD, TRUE_DI_PER_MONTH, TRUE_B_FACTOR)

LENGTHS = [12, 24, 36, 60]


def fit_eur_for_length(t, q, n_months, q_abandon=20):
    """Fit hyperbolic to the FIRST n_months of (t, q); return EUR (bbl).

    eur_hyperbolic returns bopd*months, so multiply by DAYS_PER_MONTH for bbl.
    """
    # TODO: slice the first n_months of t and q
    # TODO: popt, _ = curve_fit(arps_hyperbolic, t_n, q_n, p0=[q_n[0], 0.1, 0.5],
    #                           bounds=([1e-6, 1e-9, 1e-6], [1e7, 10.0, 0.999]))
    # TODO: qi_fit, di_fit, b_fit = popt
    # TODO: return eur_hyperbolic(qi_fit, di_fit, b_fit, q_abandon) * DAYS_PER_MONTH
    pass


def eur_by_length(t, q, lengths):
    """Map each n in `lengths` -> fit_eur_for_length(t, q, n)."""
    # TODO: return {n: fit_eur_for_length(t, q, n) for n in lengths}
    pass


true_eur_bbl = None  # TODO: eur_hyperbolic(TRUE_QI_BOPD, TRUE_DI_PER_MONTH, TRUE_B_FACTOR, Q_ABANDON_BOPD) * DAYS_PER_MONTH
eur_by_n = None      # TODO: eur_by_length(t_months, q_bopd, LENGTHS)

print("true EUR (bbl):", true_eur_bbl)
print("EUR by data length:", eur_by_n)

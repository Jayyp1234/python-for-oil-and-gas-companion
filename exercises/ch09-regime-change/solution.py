import numpy as np
from scipy.optimize import curve_fit


# ── Embedded Arps decline functions (do not edit) ────────────────────────
def arps_hyperbolic(t, qi, Di, b):
    return qi / (1.0 + b * Di * t) ** (1.0 / b)


def eur_hyperbolic(qi, Di, b, q_abandon):
    if qi <= q_abandon or b >= 1:
        return float("nan")
    return (qi ** b / (Di * (1.0 - b))) * (qi ** (1.0 - b) - q_abandon ** (1.0 - b))


# ── OD-047 rate history (OML 58): regime change at month 36 ──────────────
QI_BOPD = 2500.0
DI_PER_MONTH = 0.10
B_FACTOR = 0.6
BREAK_MONTH = 36
Q_ABANDON_BOPD = 20.0

# q is in bopd (bbl/DAY) while t and Di are per-MONTH, so eur_hyperbolic returns
# bopd*months. Multiply by days-per-month to report a true volume in barrels.
DAYS_PER_MONTH = 30.44

t_months = np.arange(0, 60, dtype=float)
q_bopd = np.empty(60)
# Months 0..35: clean hyperbolic decline.
q_bopd[:BREAK_MONTH] = arps_hyperbolic(t_months[:BREAK_MONTH], QI_BOPD,
                                       DI_PER_MONTH, B_FACTOR)
# At month 36 the effective decline jumps 50%: carry on from the month-35
# rate as a fresh hyperbolic with Di * 1.5 (same b).
_q_anchor_bopd = float(arps_hyperbolic(35.0, QI_BOPD, DI_PER_MONTH, B_FACTOR))
_di_post = DI_PER_MONTH * 1.5
for _i in range(BREAK_MONTH, 60):
    _tau = t_months[_i] - 35.0
    q_bopd[_i] = arps_hyperbolic(_tau, _q_anchor_bopd, _di_post, B_FACTOR)


def fit_single(t_months, q_bopd):
    """Fit ONE hyperbolic to the full 0..59 history; return its EUR (bbl)."""
    t_arr = np.asarray(t_months, dtype=float)
    q_arr = np.asarray(q_bopd, dtype=float)
    popt, _ = curve_fit(
        arps_hyperbolic, t_arr, q_arr,
        p0=[q_arr[0], 0.1, 0.5],
        bounds=([0.0, 1e-6, 1e-3], [1e7, 5.0, 0.999]),
        maxfev=200000,
    )
    qi, Di, b = popt
    # eur_hyperbolic returns bopd*months; convert to barrels.
    return eur_hyperbolic(qi, Di, b, Q_ABANDON_BOPD) * DAYS_PER_MONTH


def fit_segmented(t_months, q_bopd, break_month=36):
    """Fit a hyperbolic to ONLY the post-break segment; return its EUR (bbl)."""
    t_arr = np.asarray(t_months, dtype=float)
    q_arr = np.asarray(q_bopd, dtype=float)
    mask = t_arr >= break_month
    tau = t_arr[mask] - break_month  # local time, starts at 0
    q_seg = q_arr[mask]
    popt, _ = curve_fit(
        arps_hyperbolic, tau, q_seg,
        p0=[q_seg[0], 0.1, 0.5],
        bounds=([0.0, 1e-6, 1e-3], [1e7, 5.0, 0.999]),
        maxfev=200000,
    )
    qi, Di, b = popt
    # eur_hyperbolic returns bopd*months; convert to barrels.
    return eur_hyperbolic(qi, Di, b, Q_ABANDON_BOPD) * DAYS_PER_MONTH


eur_single_bbl = fit_single(t_months, q_bopd)
eur_segmented_bbl = fit_segmented(t_months, q_bopd, break_month=BREAK_MONTH)

print("single-fit EUR (bbl):   ", eur_single_bbl)
print("segmented-fit EUR (bbl):", eur_segmented_bbl)

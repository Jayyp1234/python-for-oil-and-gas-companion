import numpy as np
from scipy.optimize import linprog


# ── 4-well OML block: per-well decline + facility limits (do not edit) ────
QI = np.array([1500.0, 1000.0, 1200.0, 800.0])   # initial max rate, STB/d
DM = np.array([0.02, 0.05, 0.01, 0.08])           # monthly nominal exponential decline, 1/mo
GOR = np.array([500.0, 900.0, 400.0, 1100.0])     # gas-oil ratio, scf/STB
WC  = np.array([0.10, 0.25, 0.40, 0.05])          # water-cut, fraction
MAX_LIQUID = 4000.0   # liquid-handling limit, bbl/d
MAX_GAS = 2.5         # gas-handling limit, MMscf/d
MAX_WATER = 600.0     # water-handling limit, bbl/d
N_MONTHS = 12         # planning horizon


def qmax_at_month(qi, dm, month):
    """Arps exponential decline, element-wise: qi * exp(-dm * month).

    month = 0 returns the initial rate qi.
    """
    return qi * np.exp(-dm * month)


def optimize_month(qi, dm, gor, wc, month, max_liquid, max_gas, max_water):
    """Single-month allocation LP for the given decline month.

    Returns (rates, total_oil) with total_oil = float(rates.sum()).
    """
    qmax = qmax_at_month(qi, dm, month)
    n = len(qi)
    c = -np.ones(n)                       # linprog minimizes -> negate to maximize oil
    liquid_coeffs = 1.0 / (1.0 - wc)
    gas_coeffs = gor / 1e6
    water_coeffs = wc / (1.0 - wc)
    A_ub = np.array([liquid_coeffs, gas_coeffs, water_coeffs])
    b_ub = np.array([max_liquid, max_gas, max_water])
    bounds = [(0, m) for m in qmax]
    result = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')
    rates = result.x
    total_oil = float(rates.sum())
    return rates, total_oil


def schedule(qi, dm, gor, wc, n_months, max_liquid, max_gas, max_water):
    """Re-optimize the allocation each month for n_months.

    Returns a numpy array of length n_months whose entry m is the optimal
    total oil rate for decline month m (m = 0, 1, ..., n_months - 1).
    """
    totals = np.zeros(n_months)
    for m in range(n_months):
        _, total_oil = optimize_month(qi, dm, gor, wc, m,
                                      max_liquid, max_gas, max_water)
        totals[m] = total_oil
    return totals


monthly_totals = schedule(QI, DM, GOR, WC, N_MONTHS, MAX_LIQUID, MAX_GAS, MAX_WATER)
total_month0  = float(monthly_totals[0])
total_month11 = float(monthly_totals[11])

print("monthly_totals (STB/d):", np.round(monthly_totals, 1))
print("total_month0:", total_month0, "  total_month11:", total_month11)

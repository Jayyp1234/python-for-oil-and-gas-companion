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
    # TODO: return qi * np.exp(-dm * month)
    pass


def optimize_month(qi, dm, gor, wc, month, max_liquid, max_gas, max_water):
    """Single-month allocation LP for the given decline month.

    1. qmax = qmax_at_month(qi, dm, month)  -> each well's max rate this month.
    2. Maximize total oil (minimize -sum(rates)) with linprog, method='highs',
       subject to the chapter's three facility constraints:
         liquid:  sum(rate / (1 - wc)) <= max_liquid
         gas:     sum(rate * gor / 1e6) <= max_gas
         water:   sum(rate * wc / (1 - wc)) <= max_water
       and bounds 0 <= rate <= qmax for every well.
    Returns (rates, total_oil) with total_oil = float(rates.sum()).
    """
    # TODO: qmax = qmax_at_month(qi, dm, month)
    # TODO: n = len(qi)
    # TODO: c = -np.ones(n)                      # linprog minimizes -> negate
    # TODO: liquid_coeffs = 1.0 / (1.0 - wc)
    # TODO: gas_coeffs = gor / 1e6
    # TODO: water_coeffs = wc / (1.0 - wc)
    # TODO: A_ub = np.array([liquid_coeffs, gas_coeffs, water_coeffs])
    # TODO: b_ub = np.array([max_liquid, max_gas, max_water])
    # TODO: bounds = [(0, m) for m in qmax]
    # TODO: result = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')
    # TODO: rates = result.x
    # TODO: total_oil = float(rates.sum())
    # TODO: return rates, total_oil
    pass


def schedule(qi, dm, gor, wc, n_months, max_liquid, max_gas, max_water):
    """Re-optimize the allocation each month for n_months.

    Returns a numpy array of length n_months whose entry m is the optimal
    total oil rate for decline month m (m = 0, 1, ..., n_months - 1).
    """
    # TODO: totals = np.zeros(n_months)
    # TODO: for m in range(n_months):
    # TODO:     _, total_oil = optimize_month(qi, dm, gor, wc, m,
    # TODO:                                    max_liquid, max_gas, max_water)
    # TODO:     totals[m] = total_oil
    # TODO: return totals
    pass


# TODO: monthly_totals = schedule(QI, DM, GOR, WC, N_MONTHS, MAX_LIQUID, MAX_GAS, MAX_WATER)
# TODO: total_month0  = float(monthly_totals[0])
# TODO: total_month11 = float(monthly_totals[11])
monthly_totals = None
total_month0 = None
total_month11 = None

print("monthly_totals (STB/d):", monthly_totals)
print("total_month0:", total_month0, "  total_month11:", total_month11)

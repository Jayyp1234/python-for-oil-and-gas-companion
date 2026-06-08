import numpy as np
from scipy.optimize import linprog


# ── OML three-well allocation constants (do not edit) ────────────────────
MAX_OIL = np.array([1000.0, 800.0, 1500.0])   # max oil rate per well, STB/d
GOR = np.array([600.0, 1500.0, 400.0])        # gas-oil ratio per well, scf/STB
PIPELINE_BPD = 2500.0                          # liquid (= oil here, no water cut) cap, STB/d
GAS_MAX_MMSCFD = 2.5                           # book gas-handling limit, MMscf/d


def allocate_with_gas(max_oil, gor, pipeline, gas_max):
    """Maximize total oil subject to:
         sum(rate)                 <= pipeline   (liquid, STB/d)
         sum(rate_i * gor_i) / 1e6 <= gas_max    (MMscf/d)
         0 <= rate_i <= max_oil_i

    Return (rates, total_oil) where total_oil = float(sum(rates)).
    """
    # TODO: max_oil = np.asarray(max_oil, float); gor = np.asarray(gor, float)
    # TODO: n = len(max_oil)
    # TODO: c = -np.ones(n)                       # maximize oil = minimize -oil
    # TODO: A_ub = np.array([np.ones(n), gor / 1e6])
    # TODO: b_ub = np.array([pipeline, gas_max])
    # TODO: bounds = [(0.0, m) for m in max_oil]
    # TODO: result = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method="highs")
    # TODO: rates = result.x
    # TODO: total_oil = float(np.sum(rates))
    # TODO: return rates, total_oil
    pass


# TODO: rates_book, total_oil_book = allocate_with_gas(MAX_OIL, GOR, PIPELINE_BPD, GAS_MAX_MMSCFD)
# TODO: rates_tight, total_oil_tight = allocate_with_gas(MAX_OIL, GOR, PIPELINE_BPD, 0.8)
rates_book = None
total_oil_book = None
rates_tight = None
total_oil_tight = None

print("book gas cap 2.5 MMscf/d -> total oil (STB/d):", total_oil_book)
print("tight gas cap 0.8 MMscf/d -> total oil (STB/d):", total_oil_tight)

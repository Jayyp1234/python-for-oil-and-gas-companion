import numpy as np
from scipy.optimize import linprog


# ── OML-58 three-well allocation system (do not edit) ────────────────────
# The LP pattern below mirrors the chapter's ch13-linprog cell: linprog
# minimizes, so the objective is negated, the pipeline cap is one A_ub row,
# and the per-well maxima are box bounds.
MAX_OIL = np.array([1000.0, 800.0, 1500.0])   # STB/d per well
OP_COST = np.array([10.0, 14.0, 8.0])          # $/STB operating cost per well
PIPELINE_BPD = 2500.0                           # shared pipeline capacity, STB/d
OIL_PRICE = 75.0                                # $/bbl (house value, same as 13.9)


def allocate_max_oil(max_oil, pipeline):
    """Maximize total oil through the pipeline.

    Returns (rates, total_oil):
      rates     = per-well STB/d array (result.x) that maximizes total oil
                  subject to sum(rates) <= pipeline and 0 <= rate_i <= max_oil_i
      total_oil = float(rates.sum())
    """
    # TODO: n = len(max_oil)
    # TODO: c = -np.ones(n)                       # minimize -> negate the oil objective
    # TODO: A_ub = [[1.0] * n]                    # sum(rates) ...
    # TODO: b_ub = [pipeline]                     # ... <= pipeline
    # TODO: bounds = [(0, m) for m in max_oil]    # 0 <= rate_i <= max_oil_i
    # TODO: result = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')
    # TODO: return result.x, float(result.x.sum())
    pass


def allocate_max_profit(max_oil, op_cost, price, pipeline):
    """Maximize total profit through the pipeline.

    Returns (rates, total_profit):
      rates        = per-well STB/d array (result.x) that maximizes
                     sum((price - op_cost_i) * rate_i) under the same
                     pipeline + bound constraints
      total_profit = float(sum(margin * rates))
    """
    # TODO: n = len(max_oil)
    # TODO: margin = price - op_cost              # per-barrel profit margin
    # TODO: c = -margin                           # minimize -> negate the profit objective
    # TODO: A_ub = [[1.0] * n]
    # TODO: b_ub = [pipeline]
    # TODO: bounds = [(0, m) for m in max_oil]
    # TODO: result = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')
    # TODO: rates = result.x
    # TODO: return rates, float(np.sum(margin * rates))
    pass


# TODO: rates_oil, total_oil = allocate_max_oil(MAX_OIL, PIPELINE_BPD)
# TODO: rates_profit, total_profit = allocate_max_profit(MAX_OIL, OP_COST, OIL_PRICE, PIPELINE_BPD)
rates_oil = None
total_oil = None
rates_profit = None
total_profit = None

print("max-oil:    total_oil =", total_oil, "  rates =", rates_oil)
print("max-profit: total_profit =", total_profit, "  rates =", rates_profit)

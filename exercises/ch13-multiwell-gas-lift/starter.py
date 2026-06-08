import numpy as np
from scipy.optimize import minimize


# ── Verified gas-lift performance curve (do not edit) ────────────────────
def gas_lift_response(q_base, gas_inj, a, b):
    """
    Gas lift performance curve.

    Returns the total oil rate as a function of gas injection rate.
    The response follows a diminishing-returns curve:
        q_oil = q_base + a * gas_inj / (b + gas_inj)

    Parameters
    ----------
    q_base : float
        Natural flow rate without gas lift (STB/day).
    gas_inj : float
        Gas injection rate (Mscf/day).
    a : float
        Maximum incremental oil gain (STB/day).
    b : float
        Gas rate at half-maximum response (Mscf/day).
    """
    return q_base + a * gas_inj / (b + gas_inj)


# ── OML-58 six-well manifold constants (do not edit) ─────────────────────
WELL_NAMES = ['GL-01', 'GL-02', 'GL-03', 'GL-04', 'GL-05', 'GL-06']
Q_BASE = np.array([400.0, 200.0, 600.0, 350.0, 500.0, 300.0])   # natural rate, STB/d
A_GAIN = np.array([800.0, 500.0, 400.0, 700.0, 900.0, 600.0])   # max incremental gain, STB/d
B_HALF = np.array([300.0, 200.0, 500.0, 250.0, 400.0, 350.0])   # half-response gas, Mscf/d
TOTAL_GAS = 3500.0      # compressor capacity, Mscf/d
WELL_GAS_CAP = 1500.0   # per-well injection limit, Mscf/d


def optimize_gas_lift(q_base, a, b, total_gas, well_cap):
    """Distribute total_gas across wells to MAXIMIZE total oil.

    Use scipy.optimize.minimize(method='SLSQP') minimizing negative total oil,
    with constraint sum(g) <= total_gas, bounds 0 <= g_i <= well_cap, and
    x0 = equal split (total_gas / n).

    Returns (gas_alloc, total_opt_oil, total_equal_oil, pct_improvement):
      gas_alloc       = optimal per-well gas array (Mscf/d)
      total_opt_oil   = field oil at the optimum (STB/d)
      total_equal_oil = field oil under an equal split total_gas/n per well (STB/d)
      pct_improvement = (total_opt_oil - total_equal_oil) / total_equal_oil * 100
    """
    # TODO: n = len(q_base)
    # TODO: define neg_total_oil(g) = -sum(gas_lift_response(q_base, g, a, b))
    # TODO: constraints = [{"type": "ineq", "fun": lambda x: total_gas - np.sum(x)}]
    # TODO: bounds = [(0.0, well_cap) for _ in range(n)]
    # TODO: x0 = np.full(n, total_gas / n)
    # TODO: res = minimize(neg_total_oil, x0, method="SLSQP",
    #                      bounds=bounds, constraints=constraints)
    # TODO: gas_alloc = res.x
    # TODO: total_opt_oil = float(np.sum(gas_lift_response(q_base, gas_alloc, a, b)))
    # TODO: equal = np.full(n, total_gas / n)
    # TODO: total_equal_oil = float(np.sum(gas_lift_response(q_base, equal, a, b)))
    # TODO: pct_improvement = (total_opt_oil - total_equal_oil) / total_equal_oil * 100.0
    # TODO: return gas_alloc, total_opt_oil, total_equal_oil, pct_improvement
    pass


# TODO: gas_alloc, total_opt_oil, total_equal_oil, pct_improvement = \
#           optimize_gas_lift(Q_BASE, A_GAIN, B_HALF, TOTAL_GAS, WELL_GAS_CAP)
gas_alloc = None
total_opt_oil = None
total_equal_oil = None
pct_improvement = None

print("optimal gas alloc (Mscf/d):", gas_alloc)
print("total optimized oil (STB/d):", total_opt_oil)
print("total equal-split oil (STB/d):", total_equal_oil)
print("improvement (%):", pct_improvement)

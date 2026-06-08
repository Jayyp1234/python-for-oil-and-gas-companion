import numpy as np
from scipy.optimize import linprog


# ── Verified LP constraint structure from Chapter 13 (do not edit) ───────
# For an oil allocation x (STB/d per well), the chapter's facility loads are:
#   liquid load per well = 1 / (1 - wc)        -> total liquid  = sum(x / (1-wc))
#   gas    load per well = gor / 1e6           -> total gas     = sum(x * gor/1e6)  [MMscf/d]
#   water  load per well = wc / (1 - wc)       -> total water   = sum(x * wc/(1-wc))
# linprog MINIMIZES, so to maximize an objective we pass c = -objective_coeffs.
# (These are the exact coefficients used in the chapter's max-oil allocation.)


# ── 8-well Niger Delta field constants (do not edit) ─────────────────────
WELL_NAMES = ['A-01', 'A-02', 'A-03', 'B-01', 'B-02', 'B-03', 'C-01', 'C-02']
MAX_OIL = np.array([1200., 800., 600., 1500., 900., 1100., 700., 1000.])  # STB/d
GOR     = np.array([450., 1200., 300., 800., 600., 950., 350., 700.])     # scf/STB
WC      = np.array([0.15, 0.05, 0.45, 0.10, 0.30, 0.20, 0.50, 0.25])      # frac
OP_COST = np.array([12., 18., 8., 15., 10., 14., 7., 11.])                # $/STB
MAX_LIQUID = 6000.0   # bbl/d liquid handling
MAX_GAS    = 4.0      # MMscf/d gas processing
MAX_WATER  = 700.0    # bbl/d water disposal
OIL_PRICE  = 75.0     # $/bbl


def field_allocate(objective_coeffs, max_oil, gor, wc, max_liquid, max_gas, max_water):
    """Maximize sum(objective_coeffs_i * rate_i) subject to the three facility
    constraints and 0 <= rate_i <= max_oil_i.
    Return (rates, achieved_objective, total_oil).
    """
    # TODO: build the verified constraint matrix and RHS:
    #   A_ub = np.array([1/(1-wc), gor/1e6, wc/(1-wc)])
    #   b_ub = np.array([max_liquid, max_gas, max_water])
    # TODO: c = -np.asarray(objective_coeffs, float)   # linprog minimizes
    # TODO: bounds = [(0, m) for m in max_oil]
    # TODO: res = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')
    # TODO: rates = res.x
    # TODO: achieved = float(np.dot(objective_coeffs, rates))
    # TODO: total_oil = float(np.sum(rates))
    # TODO: return rates, achieved, total_oil
    pass


def field_report(max_oil, gor, wc, op_cost, price, max_liquid, max_gas, max_water):
    """Run two allocations (max-oil and max-profit) and return a report dict.

    Keys: 'oil_rates','total_oil','profit_rates','total_profit','naive_oil',
          'gas_used','water_used','liquid_used' (facility usage for the max-oil case).
    """
    # TODO: n = len(max_oil)
    # TODO: max-oil:    oil_rates, _, total_oil = field_allocate(np.ones(n), ...)
    # TODO: max-profit: profit_rates, total_profit, _ = field_allocate(price - op_cost, ...)
    # TODO: naive_oil = float(np.sum(max_oil))
    # TODO: facility usage on the max-oil allocation:
    #   gas_used    = float(np.sum(oil_rates * gor / 1e6))
    #   water_used  = float(np.sum(oil_rates * wc / (1 - wc)))
    #   liquid_used = float(np.sum(oil_rates / (1 - wc)))
    # TODO: return dict(oil_rates=..., total_oil=..., profit_rates=...,
    #                   total_profit=..., naive_oil=..., gas_used=...,
    #                   water_used=..., liquid_used=...)
    pass


# TODO: report = field_report(MAX_OIL, GOR, WC, OP_COST, OIL_PRICE,
#                             MAX_LIQUID, MAX_GAS, MAX_WATER)
report = None
total_oil = None
total_profit = None
naive_oil = None

if report is not None:
    print("FULL FIELD OPTIMIZATION REPORT")
    print(f"  Naive total (all wells wide open): {naive_oil:,.0f} STB/d")
    print(f"  Constrained max-oil total:         {total_oil:,.1f} STB/d")
    print(f"  Constrained max-profit:            ${total_profit:,.0f}/d")
else:
    print("report is None -- implement field_allocate and field_report")

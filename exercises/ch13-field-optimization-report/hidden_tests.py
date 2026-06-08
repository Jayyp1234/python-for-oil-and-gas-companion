import numpy as np
from scipy.optimize import linprog


# ── (a) Independent reference LP with a FRESH facility set ────────────────
# This solves the SAME 8-well allocation WITHOUT calling field_allocate, using
# a from-scratch linprog call. A hardcoded report dict cannot match this.
def _ref_total_oil(max_liquid, max_gas, max_water,
                   max_oil=MAX_OIL, gor=GOR, wc=WC):
    A_ub = np.array([1.0 / (1.0 - wc), gor / 1e6, wc / (1.0 - wc)])
    b_ub = np.array([max_liquid, max_gas, max_water])
    c = -np.ones(len(max_oil))
    bounds = [(0, m) for m in max_oil]
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')
    return float(np.sum(res.x))


# Fresh, tighter facilities the visible tests never used.
_FRESH = dict(max_liquid=5000.0, max_gas=3.0, max_water=500.0)
_fresh_report = field_report(MAX_OIL, GOR, WC, OP_COST, OIL_PRICE,
                             _FRESH['max_liquid'], _FRESH['max_gas'], _FRESH['max_water'])
_ref_fresh = _ref_total_oil(**_FRESH)
expect(_fresh_report['total_oil'], _ref_fresh, tol={"abs": 1.0},
       name="fresh facilities: total_oil matches an independent reference LP",
       hint="Your engine must actually solve the LP, not return a constant.")
expect(_ref_fresh, 3816.70, tol={"abs": 1.0},
       name="fresh facilities reference total_oil ~ 3817 STB/d")


# ── (b) Monotonicity: tighter facilities never raise total oil ───────────
_base_report = field_report(MAX_OIL, GOR, WC, OP_COST, OIL_PRICE,
                            MAX_LIQUID, MAX_GAS, MAX_WATER)
expect_true(_base_report['total_oil'] >= _fresh_report['total_oil'] - 1e-6,
            name="loosening facilities (6000,4,700 >= 5000,3,500) cannot reduce oil",
            hint="More facility capacity can only help.")

# Relaxing the BINDING water constraint must INCREASE deliverable oil.
_relaxed_report = field_report(MAX_OIL, GOR, WC, OP_COST, OIL_PRICE,
                               MAX_LIQUID, MAX_GAS, 2000.0)
_ref_relaxed = _ref_total_oil(MAX_LIQUID, MAX_GAS, 2000.0)
expect(_relaxed_report['total_oil'], _ref_relaxed, tol={"abs": 1.0},
       name="relaxed water (2000): total_oil matches independent reference LP")
expect_true(_relaxed_report['total_oil'] > _base_report['total_oil'] + 1.0,
            name="raising water cap 700 -> 2000 strictly increases oil",
            hint="Water disposal is the binding constraint at 700 bbl/d.")


# ── (c) field_allocate objective semantics ───────────────────────────────
_n = len(MAX_OIL)
# objective_coeffs = ones reproduces the max-oil total.
_rates_oil, _ach_oil, _tot_oil = field_allocate(
    np.ones(_n), MAX_OIL, GOR, WC, MAX_LIQUID, MAX_GAS, MAX_WATER)
expect(_tot_oil, _base_report['total_oil'], tol={"abs": 1e-6},
       name="field_allocate(ones) reproduces the report's max-oil total")
expect(_ach_oil, _tot_oil, tol={"abs": 1e-6},
       name="with ones objective, achieved == total_oil")

# objective_coeffs = price - op_cost gives the profit objective value.
_profit_coeffs = OIL_PRICE - OP_COST
_rates_prof, _ach_prof, _tot_prof = field_allocate(
    _profit_coeffs, MAX_OIL, GOR, WC, MAX_LIQUID, MAX_GAS, MAX_WATER)
expect(_ach_prof, _base_report['total_profit'], tol={"abs": 1e-3},
       name="field_allocate(price-op_cost) achieved == report total_profit")

# The profit-optimal plan must earn at least as much as the oil-optimal plan.
_profit_on_oil_rates = float(np.dot(_profit_coeffs, _rates_oil))
expect_true(_ach_prof >= _profit_on_oil_rates - 1e-6,
            name="profit-optimal allocation >= profit evaluated on max-oil rates",
            hint="Optimizing for profit cannot do worse than the oil plan.")


# ── (d) Feasibility: recompute every facility load from returned rates ───
def _check_feasible(rates, max_liquid, max_gas, max_water, label):
    rates = np.asarray(rates, float)
    liquid = float(np.sum(rates / (1.0 - WC)))
    gas = float(np.sum(rates * GOR / 1e6))
    water = float(np.sum(rates * WC / (1.0 - WC)))
    expect_true(liquid <= max_liquid + 1e-3,
                name=f"{label}: liquid load within cap")
    expect_true(gas <= max_gas + 1e-6,
                name=f"{label}: gas load within cap")
    expect_true(water <= max_water + 1e-3,
                name=f"{label}: water load within cap")
    expect_true(np.all(rates >= -1e-6) and np.all(rates <= MAX_OIL + 1e-6),
                name=f"{label}: per-well rates within [0, max_oil]")


_check_feasible(_base_report['oil_rates'], MAX_LIQUID, MAX_GAS, MAX_WATER, "max-oil")
_check_feasible(_base_report['profit_rates'], MAX_LIQUID, MAX_GAS, MAX_WATER, "max-profit")
_check_feasible(_fresh_report['oil_rates'], _FRESH['max_liquid'], _FRESH['max_gas'],
                _FRESH['max_water'], "fresh-facility max-oil")

# naive_oil is exactly the sum of the per-well maxima (independent recompute).
expect(_base_report['naive_oil'], float(np.sum(MAX_OIL)), tol={"abs": 1e-9},
       name="naive_oil equals an independent sum(MAX_OIL)")

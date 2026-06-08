import numpy as np
from scipy.optimize import linprog


# ── Verified OML-58 allocation dataset (do not edit) ─────────────────────
# Copied verbatim from chapter 13 (ch13-allocation-setup): the 5-well field
# data and facility limits that the production-allocation LP runs on.
MAX_OIL = np.array([1200.0, 800.0, 600.0, 1500.0, 900.0])  # STB/d  (per-well max oil rate)
GOR     = np.array([450.0, 1200.0, 300.0, 800.0, 600.0])   # scf/STB
WC      = np.array([0.15, 0.05, 0.45, 0.10, 0.30])         # water-cut fraction
OP_COST = np.array([12.0, 18.0, 8.0, 15.0, 10.0])          # $/STB oil

MAX_LIQUID = 3000.0   # facility liquid limit, bbl/d
MAX_GAS    = 2.0      # gas-handling limit, MMscf/d
MAX_WATER  = 300.0    # water-disposal limit, bbl/d

OIL_PRICE      = 75.0   # $/bbl oil
WATER_DISPOSAL = 2.50   # $/bbl water (book value)


def net_revenue_per_stb(price, op_cost, wc, disposal):
    """Per-well net revenue per STB of oil.

    Returns price - op_cost_i - disposal * (wc_i / (1 - wc_i)).
    The wc/(1 - wc) term is barrels of water produced per STB of oil, so
    disposal * wc/(1 - wc) is the disposal cost charged to each oil barrel.
    """
    # TODO: return price - op_cost - disposal * (wc / (1.0 - wc))
    pass


def optimize_net_revenue(max_oil, gor, wc, op_cost, price, disposal,
                         max_liquid, max_gas, max_water):
    """Maximise total net revenue ($/day) over the 5-well facility constraints.

    Objective: maximise sum(net_per_i * rate_i), where net_per comes from
    net_revenue_per_stb(...). Subject to the chapter's three constraints
    (liquid via 1/(1-wc), gas via gor/1e6, water via wc/(1-wc)) and bounds
    0 <= rate_i <= max_oil_i.

    Returns (rates, total_net_revenue, total_oil).
    """
    # TODO: net = net_revenue_per_stb(price, op_cost, wc, disposal)
    # TODO: c = -net                       # linprog minimises, so negate
    # TODO: A_ub = np.array([1.0 / (1.0 - wc), gor / 1e6, wc / (1.0 - wc)])
    # TODO: b_ub = np.array([max_liquid, max_gas, max_water])
    # TODO: bounds = [(0, m) for m in max_oil]
    # TODO: res = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')
    # TODO: rates = res.x
    # TODO: total_net_revenue = -res.fun
    # TODO: total_oil = float(np.sum(rates))
    # TODO: return rates, total_net_revenue, total_oil
    pass


# TODO: net_per = net_revenue_per_stb(OIL_PRICE, OP_COST, WC, WATER_DISPOSAL)
net_per = None

# TODO: rates_net, total_net, total_oil = optimize_net_revenue(
#           MAX_OIL, GOR, WC, OP_COST, OIL_PRICE, WATER_DISPOSAL,
#           MAX_LIQUID, MAX_GAS, MAX_WATER)
rates_net = None
total_net = None
total_oil = None

print("net revenue per STB ($/STB):", net_per)
print("total oil (STB/d):", total_oil)
print("total net revenue ($/d):", total_net)

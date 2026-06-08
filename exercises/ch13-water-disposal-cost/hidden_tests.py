import numpy as np
from scipy.optimize import linprog


# ── (a) Fresh args the visible tests never used: price=60, disposal=4.0 ──
# Recompute net_revenue_per_stb from scratch with an explicit Python loop
# (no broadcasting), then compare element-wise. A hardcoded array cannot
# survive a fresh price AND a fresh disposal tariff.
_fresh_price = 60.0
_fresh_disposal = 4.0
_expected_net = []
for i in range(len(WC)):
    wc_i = float(WC[i])
    op_i = float(OP_COST[i])
    water_per_oil = wc_i / (1.0 - wc_i)              # bbl water / STB oil
    _expected_net.append(_fresh_price - op_i - _fresh_disposal * water_per_oil)
_expected_net = np.array(_expected_net, dtype=float)

_got_net = np.asarray(net_revenue_per_stb(_fresh_price, OP_COST, WC, _fresh_disposal),
                      dtype=float)
for i in range(len(WC)):
    expect(float(_got_net[i]), float(_expected_net[i]), tol={"rel": 1e-4},
           name=f"fresh net/STB well {i} matches loop recompute (price=60, disposal=4)",
           hint="price - op_cost_i - disposal * wc_i/(1-wc_i).")


# ── (b) Fresh disposal tariff in the LP: disposal=10.0 (very high) ───────
# Independently re-solve the SAME LP here (this code never calls the student
# optimizer) and compare total_net and total_oil. The visible answer was
# $153,342/d at disposal=2.50; at disposal=10 the net falls to a DIFFERENT
# value, so a `return 153341.85` stub is defeated outright.
def _reference_lp(disposal):
    net = OIL_PRICE - OP_COST - disposal * (WC / (1.0 - WC))
    c = -net
    A_ub = np.array([1.0 / (1.0 - WC), GOR / 1e6, WC / (1.0 - WC)])
    b_ub = np.array([MAX_LIQUID, MAX_GAS, MAX_WATER])
    bounds = [(0, m) for m in MAX_OIL]
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method="highs")
    return res.x, -res.fun, float(np.sum(res.x))

_ref_rates10, _ref_net10, _ref_oil10 = _reference_lp(10.0)
_stu_rates10, _stu_net10, _stu_oil10 = optimize_net_revenue(
    MAX_OIL, GOR, WC, OP_COST, OIL_PRICE, 10.0,
    MAX_LIQUID, MAX_GAS, MAX_WATER)

expect(_stu_net10, _ref_net10, tol={"abs": 1.0},
       name="disposal=10: total net matches an independent linprog solve",
       hint="Re-solve the LP with disposal=10; do not reuse the disposal=2.50 answer.")
expect(_stu_oil10, _ref_oil10, tol={"abs": 1.0},
       name="disposal=10: total oil matches an independent linprog solve")
# Sanity: the fresh-disposal net must genuinely differ from the visible anchor.
expect_true(abs(_stu_net10 - 153341.85) > 100.0,
            name="disposal=10 net is a fresh number, not the book 153,342 stub")


# ── (c) Physical relationships ──────────────────────────────────────────
_rates_base, _net_base, _oil_base = optimize_net_revenue(
    MAX_OIL, GOR, WC, OP_COST, OIL_PRICE, WATER_DISPOSAL,
    MAX_LIQUID, MAX_GAS, MAX_WATER)

# 1) You can never produce more oil than the sum of per-well maxima.
expect_true(_oil_base <= float(np.sum(MAX_OIL)) + 1e-6,
            name="total oil never exceeds the sum of per-well max rates",
            hint="The LP bounds cap each rate at max_oil_i.")

# 2) Monotonicity: raising the water-disposal tariff can only LOWER (never
#    raise) total net revenue, because the same barrels now cost more to
#    dispose of. Check across disposal in {0, 2.50, 10}.
_nets = []
for d in (0.0, 2.50, 10.0):
    _, _n, _ = optimize_net_revenue(MAX_OIL, GOR, WC, OP_COST, OIL_PRICE, d,
                                    MAX_LIQUID, MAX_GAS, MAX_WATER)
    _nets.append(_n)
expect_true(_nets[0] >= _nets[1] - 1e-6 and _nets[1] >= _nets[2] - 1e-6,
            name="total net revenue is non-increasing as disposal cost rises",
            hint="Higher disposal tariff cannot increase profit.")

# 3) With disposal=0 the objective reduces to the pure gross margin
#    (price - op_cost). Solve that gross-margin LP independently and confirm
#    the student's disposal=0 allocation matches both oil and net.
def _gross_margin_lp():
    gm = OIL_PRICE - OP_COST            # $/STB gross margin, no water charge
    c = -gm
    A_ub = np.array([1.0 / (1.0 - WC), GOR / 1e6, WC / (1.0 - WC)])
    b_ub = np.array([MAX_LIQUID, MAX_GAS, MAX_WATER])
    bounds = [(0, m) for m in MAX_OIL]
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method="highs")
    return -res.fun, float(np.sum(res.x))

_gm_net, _gm_oil = _gross_margin_lp()
_rates0, _net0, _oil0 = optimize_net_revenue(
    MAX_OIL, GOR, WC, OP_COST, OIL_PRICE, 0.0,
    MAX_LIQUID, MAX_GAS, MAX_WATER)
expect(_net0, _gm_net, tol={"abs": 1.0},
       name="disposal=0 net equals the pure gross-margin LP",
       hint="With no disposal charge, net revenue = (price - op_cost) margin.")
expect(_oil0, _gm_oil, tol={"abs": 1.0},
       name="disposal=0 oil equals the pure gross-margin LP")

# 4) net_revenue_per_stb must strictly decrease as the disposal tariff rises
#    on any water-bearing well (the disposal term is added cost).
_lo = np.asarray(net_revenue_per_stb(OIL_PRICE, OP_COST, WC, 1.0), dtype=float)
_hi = np.asarray(net_revenue_per_stb(OIL_PRICE, OP_COST, WC, 5.0), dtype=float)
expect_true(np.all(_hi < _lo),
            name="per-well net/STB falls when disposal tariff rises (every well has water)",
            hint="All five wells have wc > 0, so a higher disposal cost cuts each margin.")

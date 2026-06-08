import numpy as np

# The two student functions exist.
expect_true(callable(net_revenue_per_stb), name="net_revenue_per_stb is a function")
expect_true(callable(optimize_net_revenue), name="optimize_net_revenue is a function")

# net_per is the per-well array, one entry per well.
expect_true(net_per is not None and len(net_per) == len(MAX_OIL),
            name="net_per has one net-revenue value per well",
            hint="Return price - op_cost - disposal * wc/(1-wc) as an array.")

# ── Per-well net revenue magnitudes ($/STB) ─────────────────────────────
# Well A-01 (15% WC, $12/STB op cost).
expect(net_per[0], 62.5588, tol={"rel": 1e-3},
       name="well A-01 net revenue ~ 62.56 $/STB",
       hint="75 - 12 - 2.50*(0.15/0.85).")
# Well A-03 has the field's WORST water cut (45%) yet the BEST net/STB,
# because its $8/STB operating cost is the cheapest of all five wells.
expect(net_per[2], 64.9545, tol={"rel": 1e-3},
       name="well A-03 net revenue ~ 64.95 $/STB (best, despite 45% WC)",
       hint="75 - 8 - 2.50*(0.45/0.55); low op cost wins.")
# Well A-02 ($18/STB op cost) is the LEAST profitable per STB.
expect_true(net_per[1] == net_per.min(),
            name="well A-02 is the lowest net-revenue well (highest op cost)")

# ── Optimised totals at the book disposal cost (2.50 $/bbl) ──────────────
expect(total_oil, 2558.436, tol={"abs": 1.0},
       name="optimal total oil ~ 2558 STB/d",
       hint="Sum of the optimised per-well rates.")
expect(total_net, 153341.85, tol={"abs": 5.0},
       name="optimal total net revenue ~ $153,342/d",
       hint="-res.fun from the net-revenue LP.")

# ── Facility feasibility of the returned allocation ─────────────────────
_rates = np.asarray(rates_net, dtype=float)
_liquid = float(np.sum(_rates / (1.0 - WC)))
_gas = float(np.sum(_rates * GOR / 1e6))
_water = float(np.sum(_rates * WC / (1.0 - WC)))

expect(_water, MAX_WATER, tol={"abs": 1.0},
       name="water disposal binds at its 300 bbl/d limit")
expect(_gas, MAX_GAS, tol={"abs": 1e-3},
       name="gas handling binds at its 2.0 MMscf/d limit")
expect_true(_liquid <= MAX_LIQUID + 1e-6,
            name="total liquid stays within the 3000 bbl/d limit",
            hint="Liquid = sum(rate / (1 - wc)).")

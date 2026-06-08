import math


# ── Independent recompute of the Bukacek-form correlation (no student call) ─
# Re-implement W = A/P + B from scratch with the same A(T), B(T) constants.
def _ref_water_content(T_F, P_psia):
    T_R = T_F + 459.67
    A = math.pow(10.0, -2984.404 / T_R + 10.05791)
    B = math.pow(10.0, -2111.516 / T_R + 4.40081)
    return A / P_psia + B


# ── Fresh inputs the visible tests never used ───────────────────────────
# 150 F inlet, 1500 psia line, 30 F dew-point spec. A hardcoded
# {57.39, 3.14, 54.25} solution cannot survive this.
_dh2 = dehydration(150.0, 1500.0, 30.0)
expect_true({"W_in", "W_out", "W_removed"} <= set(_dh2),
            name="fresh case: dehydration still returns the three keys")

_ref_in2 = _ref_water_content(150.0, 1500.0)
_ref_out2 = _ref_water_content(30.0, 1500.0)
expect(_dh2["W_in"], _ref_in2, tol={"rel": 1e-4},
       name="fresh W_in matches an independent from-scratch correlation",
       hint="W_in = water_content(T_inlet, P) -- both must agree.")
expect(_dh2["W_out"], _ref_out2, tol={"rel": 1e-4},
       name="fresh W_out matches an independent from-scratch correlation")
expect(_dh2["W_removed"], _ref_in2 - _ref_out2, tol={"rel": 1e-4},
       name="fresh W_removed matches the independent recompute")
expect_true(_dh2["W_removed"] > 0,
            name="fresh case: water removed is positive (30 F << 150 F)")

# ── Cross-check the underlying correlation at extra fresh (T, P) ─────────
for _T, _P in [(120.0, 800.0), (60.0, 2000.0), (200.0, 1200.0), (40.0, 600.0)]:
    expect(water_content(_T, _P), _ref_water_content(_T, _P), tol={"rel": 1e-6},
           name=f"water_content({_T},{_P}) matches independent recompute")

# ── Relationship 1: water content DECREASES with pressure at fixed T ─────
# A constant-return solution cannot reproduce this monotone trend.
_w_2000 = water_content(100.0, 2000.0)
_w_1000 = water_content(100.0, 1000.0)
_w_500 = water_content(100.0, 500.0)
expect_true(_w_2000 < _w_1000 < _w_500,
            name="water content falls as pressure rises (100 F: 2000<1000<500 psia)",
            hint="Higher line pressure -> gas holds less water (W = A/P + B).")

# ── Relationship 2: water content INCREASES with temperature at fixed P ──
_w_150 = water_content(150.0, 1000.0)
_w_100 = water_content(100.0, 1000.0)
_w_60 = water_content(60.0, 1000.0)
expect_true(_w_150 > _w_100 > _w_60,
            name="water content rises with temperature (1000 psia: 150>100>60 F)",
            hint="Hotter gas carries more water vapour.")

# ── Relationship 3: W_removed is exactly W_in - W_out, and positive ──────
_dh3 = dehydration(100.0, 1000.0, -10.0)
expect(_dh3["W_removed"], _dh3["W_in"] - _dh3["W_out"], tol={"rel": 1e-9},
       name="W_removed == W_in - W_out exactly")
expect_true(_dh3["W_removed"] > 0,
            name="W_removed > 0 because the dew point sits far below inlet temp")

# Both W_in and W_out must use the SAME pressure (evaluated at P, not Pi vs Pj).
expect(_dh3["W_out"], water_content(-10.0, 1000.0), tol={"rel": 1e-9},
       name="W_out is evaluated at the operating pressure (same P as W_in)")

# ── Relationship 4: canonical McKetta chart read lands in the field band ─
expect_true(55.0 <= water_content(100.0, 1000.0) <= 65.0,
            name="water_content(100 F,1000 psia) in [55,65] lb/MMscf (chart value)",
            hint="The canonical McKetta-Wehe read at 100 F / 1000 psia is ~57.")

import numpy as np


# ── Round-trip the Standing inverse at every graded pressure ──────────────
# rs_from_standing_pb must invert standing_bubble_point exactly: feed its
# output back in and recover P. A hardcoded table cannot fake this.
for _P in [1000.0, 2000.0, 3000.0, 4000.0]:
    _rs = rs_from_standing_pb(_P, gamma_g, T_F, API)
    expect(standing_bubble_point(_rs, gamma_g, T_F, API), _P,
           tol={"abs": 1e-4},
           name=f"Standing inverse round-trips at P={int(_P)} psia")


# ── Round-trip on a FRESH fluid (different API/gamma/T) ───────────────────
# Catches an inverse that hardcodes this exercise's fluid constants.
_rs_fresh = rs_from_standing_pb(2750.0, gamma_g=0.72, T_F=180.0, API=35.0)
expect(standing_bubble_point(_rs_fresh, 0.72, 180.0, 35.0), 2750.0,
       tol={"abs": 1e-4},
       name="Standing inverse round-trips on a fresh fluid")


# ── Independent definitional recompute of one Vasquez-Beggs value ─────────
# Recompute Rs at 3000 psia from the VB formula by hand (API=28 <= 30 ->
# C1,C2,C3 = 0.0362, 1.0937, 25.724) and compare to the table entry.
_C1, _C2, _C3 = 0.0362, 1.0937, 25.724
_vb_ref_3000 = _C1 * gamma_gs * 3000.0 ** _C2 * np.exp(_C3 * API / (T_F + 460.0))
expect(table[3000.0]["rs_vb"], float(_vb_ref_3000), tol={"abs": 1e-6},
       name="rs_vb at 3000 psia matches independent VB recompute")


# ── Independent definitional recompute of one Standing-inverse value ──────
_exp = 0.00091 * T_F - 0.0125 * API
_st_ref_4000 = gamma_g * ((4000.0 / 18.2 + 1.4) / 10 ** _exp) ** (1.0 / 0.83)
expect(table[4000.0]["rs_standing"], float(_st_ref_4000), tol={"abs": 1e-6},
       name="rs_standing at 4000 psia matches independent inverse recompute")


# ── The author's table must reproduce a fresh rs_table call ───────────────
_fresh = rs_table([1500.0, 2500.0])
expect(_fresh[2500.0]["rs_standing"],
       rs_from_standing_pb(2500.0, gamma_g, T_F, API), tol={"abs": 1e-6},
       name="rs_table reuses rs_from_standing_pb for a fresh pressure")
expect(_fresh[1500.0]["rs_vb"],
       float(vasquez_beggs_Rs(1500.0, T_F, API, gamma_gs)), tol={"abs": 1e-6},
       name="rs_table reuses vasquez_beggs_Rs for a fresh pressure")


# ── Anchored physical relationship: monotone & positive across pressures ──
_st = [table[P]["rs_standing"] for P in PRESSURES]
_vb = [table[P]["rs_vb"] for P in PRESSURES]
expect_true(all(s > 0 for s in _st) and all(v > 0 for v in _vb),
            name="all tabulated Rs values are positive")
expect_true(all(b > a for a, b in zip(_st, _st[1:])),
            name="Standing-inverse Rs is strictly increasing with pressure")
expect_true(all(b > a for a, b in zip(_vb, _vb[1:])),
            name="Vasquez-Beggs Rs is strictly increasing with pressure")

# Doubling pressure must raise Standing Rs (it depends on P through the
# (P/18.2 + 1.4)**(1/0.83) term), anchoring direction independent of the table.
expect_true(rs_from_standing_pb(4000.0, gamma_g, T_F, API)
            > rs_from_standing_pb(2000.0, gamma_g, T_F, API),
            name="higher pressure yields higher Standing-inverse Rs")

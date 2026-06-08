import numpy as np


# ── Independent definitional recompute of one base-fluid row's Bo ────────
# Do NOT trust the user's dict values: rebuild Bo from the raw correlations
# for the P=2000 psia (saturated) row so a hardcoded report cannot pass.
_gamma_o = api_to_sg(BASE_API)
_pb = standing_bubble_point(BASE_RS_AT_PB, BASE_GAMMA_G, BASE_T_F, BASE_API)

_row2000 = next(r for r in report if r["p_psia"] == 2000.0)
expect(_row2000["state"], "saturated", name="P=2000 psia row is saturated")

_rs_ref = float(vasquez_beggs_Rs(2000.0, BASE_T_F, BASE_API, BASE_GAMMA_G))
expect(_row2000["rs_scf_stb"], _rs_ref, tol={"abs": 1e-6},
       name="saturated Rs matches Vasquez-Beggs recompute")

_bo_ref = float(standing_Bo(_rs_ref, BASE_GAMMA_G, _gamma_o, BASE_T_F))
expect(_row2000["bo_rb_stb"], _bo_ref, tol={"abs": 1e-6},
       name="P=2000 psia Bo matches independent Standing recompute")

_muod_ref = float(beggs_robinson_dead_oil(BASE_T_F, BASE_API))
_mu_ref = float(beggs_robinson_live_oil(_muod_ref, _rs_ref))
expect(_row2000["mu_cp"], _mu_ref, tol={"abs": 1e-6},
       name="P=2000 psia live-oil viscosity matches Beggs-Robinson recompute")


# ── Call the function on a FRESH fluid (different API/gas/temperature) ────
# API=38 -> uses the >30 Vasquez-Beggs branch; lighter oil, lower viscosity.
_fresh_API, _fresh_gg, _fresh_T, _fresh_rs = 38.0, 0.82, 210.0, 720.0
_fresh = pvt_report(_fresh_API, _fresh_gg, _fresh_T, _fresh_rs,
                    [5000.0, 2500.0, 1500.0, 800.0])
expect(len(_fresh), 4, name="fresh-fluid report has one row per pressure")

_pb_fresh = standing_bubble_point(_fresh_rs, _fresh_gg, _fresh_T, _fresh_API)
for r in _fresh:
    _want_state = "undersaturated" if r["p_psia"] >= _pb_fresh else "saturated"
    expect(r["state"], _want_state,
           name=f"fresh fluid P={r['p_psia']:.0f}: state by P vs Pb")
    if r["p_psia"] >= _pb_fresh:
        expect(r["rs_scf_stb"], _fresh_rs, tol={"abs": 1e-9},
               name=f"fresh fluid P={r['p_psia']:.0f}: Rs pinned at Rs_at_Pb")
    else:
        expect_true(r["rs_scf_stb"] < _fresh_rs,
                    name=f"fresh fluid P={r['p_psia']:.0f}: Rs below Rs_at_Pb")
        _rs_e = float(vasquez_beggs_Rs(r["p_psia"], _fresh_T, _fresh_API, _fresh_gg))
        expect(r["rs_scf_stb"], _rs_e, tol={"abs": 1e-6},
               name=f"fresh fluid P={r['p_psia']:.0f}: Rs matches Vasquez-Beggs")


# ── Anchored physical relationships ──────────────────────────────────────
# 1) Dissolved gas cuts viscosity: live mu at the bubble point is well below
#    dead-oil mu. (mu_od ≈ 2.63 cp, live at Rs=550 ≈ 0.68 cp on the base fluid.)
_mu_dead_base = float(beggs_robinson_dead_oil(BASE_T_F, BASE_API))
_undersat = [r for r in report if r["state"] == "undersaturated"]
expect_true(all(r["mu_cp"] < _mu_dead_base for r in _undersat),
            name="live-oil viscosity is below dead-oil viscosity",
            hint="Dissolved gas thins the oil - live mu << dead mu.")

# 2) As pressure drops below Pb, gas leaves solution: Rs is monotonically
#    decreasing across the saturated rows (which are in descending-P order).
_sat = [r for r in report if r["state"] == "saturated"]
_rs_sat = [r["rs_scf_stb"] for r in _sat]
expect_true(all(b < a for a, b in zip(_rs_sat, _rs_sat[1:])),
            name="saturated Rs decreases as pressure falls",
            hint="Lower pressure -> less gas held in solution.")

# 3) Losing dissolved gas shrinks the oil: Bo at the saturated rows is below
#    Bo at the undersaturated rows (Bo peaks at/above the bubble point here).
_bo_sat_max = max(r["bo_rb_stb"] for r in _sat)
_bo_under_min = min(r["bo_rb_stb"] for r in _undersat)
expect_true(_bo_sat_max < _bo_under_min,
            name="saturated Bo sits below undersaturated Bo",
            hint="Below Pb gas escapes and the oil shrinks, lowering Bo.")

# 4) Every Rs is non-negative and never exceeds Rs_at_Pb (the saturation cap).
expect_true(all(0.0 <= r["rs_scf_stb"] <= BASE_RS_AT_PB + 1e-9 for r in report),
            name="0 <= Rs <= Rs_at_Pb on every row")

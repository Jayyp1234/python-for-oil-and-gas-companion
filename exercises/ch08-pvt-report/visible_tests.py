# One row per pressure, in order, each a dict with the five report keys.
expect(len(report), len(PRESSURES), name="report has one row per pressure")
_required = {"p_psia", "rs_scf_stb", "bo_rb_stb", "mu_cp", "state"}
expect_true(all(_required <= set(r) for r in report),
            name="every row has p_psia, rs_scf_stb, bo_rb_stb, mu_cp, state")
expect_true([r["p_psia"] for r in report] == [float(p) for p in PRESSURES],
            name="rows follow the input pressure order")

# Bubble point of the base fluid lands near 2525 psia (Standing).
_pb = standing_bubble_point(BASE_RS_AT_PB, BASE_GAMMA_G, BASE_T_F, BASE_API)
expect(_pb, 2525.0, tol={"abs": 5.0}, name="base-fluid Pb ≈ 2525 psia")

# Above Pb the oil is undersaturated and Rs is pinned at Rs_at_Pb.
_above = next(r for r in report if r["p_psia"] == 4000.0)
expect(_above["state"], "undersaturated", name="P=4000 psia is undersaturated")
expect(_above["rs_scf_stb"], BASE_RS_AT_PB, tol={"abs": 1e-9},
       name="undersaturated Rs is pinned at Rs_at_Pb (550)")

# Below Pb the oil is saturated and dissolved gas has dropped out.
_below = next(r for r in report if r["p_psia"] == 1000.0)
expect(_below["state"], "saturated", name="P=1000 psia is saturated")
expect_true(_below["rs_scf_stb"] < BASE_RS_AT_PB,
            name="saturated Rs has fallen below Rs_at_Pb",
            hint="Below the bubble point, gas comes out of solution as P drops.")

# Bo and mu are physically present and positive on every row.
expect_true(all(r["bo_rb_stb"] > 1.0 for r in report),
            name="Bo > 1.0 RB/STB on every row")
expect_true(all(r["mu_cp"] > 0.0 for r in report),
            name="live-oil viscosity is positive on every row")

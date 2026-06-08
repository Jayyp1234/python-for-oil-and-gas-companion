import numpy as np

# ── Independent recompute of the whole study (no trusting study[...]) ─────────
# Rebuild every term from the raw inputs so a hardcoded dict cannot pass.
_F, _Eo, _Eg, _Efw, _Rp, _dP = calculate_mbe_terms(
    P_psi, Np_stb, Gp_scf, Wp_stb, Bo, Bg, Rs, Bw,
    Boi, Bgi, Rsi, Swi, cw, cf, Pi
)
_x = _Eo + _Efw
_N, _r2 = ooip_through_origin(_x[1:], _F[1:])

expect(study["ooip_stb"], _N, tol={"rel": 1e-9},
       name="ooip_stb matches an independent Havlena-Odeh recompute")
expect(study["r2"], _r2, tol={"rel": 1e-9},
       name="r2 matches the independent fit")

# rf and withdrawal_rb must be recomputed, not pinned to constants.
expect(study["rf"], Np_stb[-1] / study["ooip_stb"], tol={"rel": 1e-9},
       name="rf is exactly Np_last / ooip_stb")
expect(study["withdrawal_rb"], float(_F[-1]), tol={"rel": 1e-9},
       name="withdrawal_rb is exactly F[-1]")

# ── Physical anchors on the undersaturated signature ─────────────────────────
# Eo must be POSITIVE and strictly rising: above Pb the oil expands as P drops.
expect_true(_Eo[1] > 0.0 and _Eo[-1] > _Eo[1],
            name="Eo > 0 and rises as pressure drops (undersaturated)",
            hint="Bo increases toward the bubble point, so (Bo - Boi) > 0.")
# Above Pb the gas term cancels (Rp = Rsi), so F collapses to Np*Bo.
expect_true(np.allclose(_F, Np_stb * Bo, rtol=1e-9),
            name="above Pb the gas term cancels: F = Np * Bo")
# Pure depletion -> F/(Eo+Efw) is flat at N at every step.
_y = _F[1:] / _x[1:]
expect_true(np.allclose(_y, _N, rtol=0.005),
            name="drive plot F/(Eo+Efw) is flat ≈ N (depletion drive)")

# ── Fresh input A: scale Np by 2x -> twice the withdrawal at the same drives ──
_Np2 = Np_stb * 2.0
_s2 = material_balance_study(
    P_psi, _Np2, Bo, Rs, Bg, Bw, Wp_stb, _Np2 * 600.0,
    Boi, Bgi, Rsi, Swi, cw, cf, Pi
)
# Same pressures -> same (Eo+Efw); doubling F doubles the fitted slope N.
expect(_s2["ooip_stb"], 2.0 * study["ooip_stb"], tol={"rel": 1e-9},
       name="doubling Np at fixed pressure doubles the implied OOIP slope")
expect(_s2["rf"], _Np2[-1] / _s2["ooip_stb"], tol={"rel": 1e-9},
       name="fresh-case rf = Np_last / ooip_stb")
expect(_s2["withdrawal_rb"], float((_Np2 * Bo)[-1]), tol={"rel": 1e-9},
       name="fresh-case withdrawal_rb = (Np*Bo)[-1]")
expect(_s2["drive"], "depletion",
       name="proportional production keeps a flat depletion plot")

# ── Fresh input B: aquifer-supported production -> 'water drive' ──────────────
# Production climbs far faster than expansion alone allows, so F outruns
# N*(Eo+Efw) and the drive plot RISES steeply -> external (water) drive.
_Np_wd = np.array([0.0, 300000.0, 700000.0, 1200000.0, 1900000.0, 2800000.0])
_s_wd = material_balance_study(
    P_psi, _Np_wd, Bo, Rs, Bg, Bw, Wp_stb, _Np_wd * 600.0,
    Boi, Bgi, Rsi, Swi, cw, cf, Pi
)
expect_true(_s_wd["drive"] != "depletion",
            name="aquifer-supported case is NOT diagnosed as depletion",
            hint="A rising F/(Eo+Efw) trend means external energy feeds the reservoir.")
expect(_s_wd["drive"], "water drive",
       name="strongly rising drive plot -> 'water drive'")

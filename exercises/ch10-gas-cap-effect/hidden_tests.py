import numpy as np

# ── Independent recompute of the with-cap OOIP from raw arrays ───────────
# Rebuild F, Eo, Efw, Eg from the canonical data so a hardcoded dict can't pass.
_F, _Eo, _Eg, _Efw, _Rp, _dP = calculate_mbe_terms(
    P_psi, Np_stb, Gp_scf, Wp_stb, Bo, Bg, Rs, Bw,
    Boi, Bgi, Rsi, Swi, cw, cf, Pi,
)

_x_cap = _Eo + _Efw + M_GASCAP * _Eg
_N_cap_ref, _r2_cap = ooip_through_origin(_x_cap[1:], _F[1:])
expect(result["n_with_cap"], float(_N_cap_ref), tol={"rel": 1e-6},
       name="n_with_cap matches an independent through-origin recompute")

_x_no = _Eo + _Efw
_N_no_ref, _r2_no = ooip_through_origin(_x_no[1:], _F[1:])
expect(result["n_no_cap"], float(_N_no_ref), tol={"rel": 1e-6},
       name="n_no_cap matches an independent through-origin recompute")

# Both fits track the data tightly through the origin.
expect_true(_r2_cap > 0.98, name="with-cap fit R^2 > 0.98")
expect_true(_r2_no > 0.999, name="no-cap fit R^2 > 0.999 (clean depletion-style line)")

# ── Physical anchors above the bubble point ──────────────────────────────
# Above Pb the gas term in F cancels (Rp == Rs), so F = Np*Bo exactly.
expect(_F, Np_stb * Bo, tol={"abs": 1e-6},
       name="above Pb: F = Np*Bo (the (Rp - Rs) gas term cancels)")
# Eo is positive and rises (undersaturated: Bo expands as P drops).
expect_true(np.all(_Eo[1:] > 0.0) and np.all(np.diff(_Eo) > 0.0),
            name="Eo > 0 and rises (undersaturated oil expansion)")
# Eg starts at 0 (Bg == Bgi at t=0) and the t=0 point is correctly skipped.
expect(_Eg[0], 0.0, tol={"abs": 1e-12}, name="Eg = 0 at initial pressure")

# ── ooip_with_gascap monotonicity: bigger m -> smaller N ─────────────────
_N_m0   = ooip_with_gascap(_F, _Eo, _Efw, _Eg, 0.0)
_N_m02  = ooip_with_gascap(_F, _Eo, _Efw, _Eg, 0.2)
_N_m04  = ooip_with_gascap(_F, _Eo, _Efw, _Eg, 0.4)
expect_true(_N_m0 > _N_m02 > _N_m04,
            name="larger assumed gas cap m yields smaller OOIP",
            hint="x grows with m, so the through-origin slope N shrinks.")
expect(_N_m04, result["n_with_cap"], tol={"rel": 1e-9},
       name="ooip_with_gascap(...,0.4) equals the reported n_with_cap")

# ── FRESH gas-cap reservoir (different rock, fluids, history) ────────────
# A smaller pool with a faster-swelling gas cap and a real Bo expansion.
_P2  = np.array([5000.0, 4800.0, 4600.0, 4400.0, 4200.0])
_Np2 = np.array([0.0, 120000.0, 245000.0, 372000.0, 501000.0])
_Bo2 = np.array([1.28000, 1.28250, 1.28500, 1.28750, 1.29000])
_Rs2 = np.full(5, 720.0)
_Bg2 = np.array([0.00075, 0.00081, 0.00088, 0.00096, 0.00105])  # rises as P drops
_Bw2 = 1.03
_Wp2 = np.zeros(5)
_Gp2 = _Np2 * 720.0
_Boi2, _Bgi2, _Rsi2, _Swi2, _cw2, _cf2, _Pi2 = 1.28000, 0.00075, 720.0, 0.20, 3.0e-6, 4.5e-6, 5000.0

_F2, _Eo2, _Eg2, _Efw2, _Rp2, _dP2 = calculate_mbe_terms(
    _P2, _Np2, _Gp2, _Wp2, _Bo2, _Bg2, _Rs2, _Bw2,
    _Boi2, _Bgi2, _Rsi2, _Swi2, _cw2, _cf2, _Pi2,
)

# Fresh Eg is positive and grows.
expect_true(np.all(_Eg2[1:] > 0.0) and np.all(np.diff(_Eg2) > 0.0),
            name="fresh-block Eg > 0 and grows")

# ooip_with_gascap on the fresh block matches an independent recompute,
# and the with-cap estimate stays below the no-cap one.
_xc2 = _Eo2 + _Efw2 + 0.3 * _Eg2
_Nc2_ref, _ = ooip_through_origin(_xc2[1:], _F2[1:])
expect(ooip_with_gascap(_F2, _Eo2, _Efw2, _Eg2, 0.3), float(_Nc2_ref),
       tol={"rel": 1e-6},
       name="fresh-block with-cap OOIP matches the through-origin recompute")
expect_true(
    ooip_with_gascap(_F2, _Eo2, _Efw2, _Eg2, 0.3)
    < ooip_with_gascap(_F2, _Eo2, _Efw2, _Eg2, 0.0),
    name="fresh block: ignoring the gas cap still OVERESTIMATES OOIP",
)

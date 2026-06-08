import numpy as np

# ── Fresh inputs the visible tests never used ────────────────────────────
# Different gravity (0.65), temperature (200 F), and pressures than the
# 0.70 / 250 F validation case. A hardcoded table cannot satisfy these.
_FRESH_P = [3000.0, 5000.0]
_FRESH_T = 200.0
_FRESH_G = 0.65
_tbl = gas_property_table(_FRESH_P, _FRESH_T, _FRESH_G)

expect_true(_tbl.shape[0] == 2,
            name="fresh table has one row per pressure (2 rows)")
for _c in ["P (psia)", "Z", "Bg (rcf/scf)", "rho (lb/ft3)", "mu (cp)", "cg (1/psi)"]:
    expect_true(_c in _tbl.columns, name=f"fresh table has column '{_c}'")

_P = np.asarray(_tbl["P (psia)"], dtype=float)
_Z = np.asarray(_tbl["Z"], dtype=float)
_Bg = np.asarray(_tbl["Bg (rcf/scf)"], dtype=float)
_rho = np.asarray(_tbl["rho (lb/ft3)"], dtype=float)
_mu = np.asarray(_tbl["mu (cp)"], dtype=float)
_cg = np.asarray(_tbl["cg (1/psi)"], dtype=float)


# ── Independent recompute (does NOT call gas_property_table) ─────────────
# Re-derive Bg, rho and the Lee viscosity from scratch using the chapter's
# closed-form constants, taking the student's reported Z as the only input.
# This pins every cell without trusting the student's own gas_* helpers.
_T_R = _FRESH_T + 459.67
_Mg = 28.97 * _FRESH_G

for _i in range(len(_FRESH_P)):
    _z = _Z[_i]
    _p = _P[_i]

    # Bg = 0.02827 * Z * T_R / P   (reservoir cubic feet per scf)
    _bg_ref = 0.02827 * _z * _T_R / _p
    expect(_Bg[_i], _bg_ref, tol={"rel": 1e-3},
           name=f"fresh Bg row {_i} matches 0.02827*Z*T_R/P recompute")

    # rho = 2.7 * gamma_g * P / (Z * T_R)   (lb/ft3)
    _rho_ref = 2.7 * _FRESH_G * _p / (_z * _T_R)
    expect(_rho[_i], _rho_ref, tol={"rel": 1e-3},
           name=f"fresh rho row {_i} matches 2.7*g*P/(Z*T_R) recompute")

    # Lee-Gonzalez-Eakin viscosity, rebuilt from scratch.
    _rho_gcc = _rho_ref / 62.428
    _K = (9.4 + 0.02 * _Mg) * _T_R**1.5 / (209 + 19 * _Mg + _T_R)
    _X = 3.5 + 986 / _T_R + 0.01 * _Mg
    _Y = 2.4 - 0.2 * _X
    _mu_ref = 1e-4 * _K * np.exp(_X * _rho_gcc**_Y)
    expect(_mu[_i], _mu_ref, tol={"rel": 1e-3},
           name=f"fresh mu row {_i} matches Lee-Gonzalez-Eakin recompute")


# ── Physical relationships across the fresh table ────────────────────────
# (1) Bg strictly DECREASES with pressure (gas compresses).
expect_true(np.all(np.diff(_Bg) < 0.0),
            name="Bg strictly decreases as pressure rises (gas compresses)",
            hint="Higher pressure packs more scf into each reservoir cubic foot.")

# (2) rho strictly INCREASES with pressure.
expect_true(np.all(np.diff(_rho) > 0.0),
            name="rho strictly increases as pressure rises")

# (3) Ideal-gas identity: Bg * P / Z == 0.02827 * T_R on EVERY row.
#     This catches a Z that is not threaded into Bg correctly.
_ideal = 0.02827 * _T_R
for _i in range(len(_FRESH_P)):
    expect(_Bg[_i] * _P[_i] / _Z[_i], _ideal, tol={"rel": 1e-4},
           name=f"row {_i}: Bg*P/Z equals 0.02827*T_R (ideal-gas skeleton)",
           hint="If this fails, the Z in 'Z' is not the Z used for Bg.")

# (4) cg is positive, O(1e-4) 1/psi, and decreases with pressure.
expect_true(np.all(_cg > 0.0),
            name="cg is positive on every row")
expect_true(np.all((_cg > 1e-5) & (_cg < 1e-2)),
            name="cg is O(1e-4) 1/psi (field-realistic magnitude)")
expect_true(np.all(np.diff(_cg) < 0.0),
            name="cg decreases as pressure rises")


# ── Cross-check the reported scalars against an independent extraction ────
# Recompute Z at 2000 psia (0.70 / 250 F) without the student's table.
_g0, _t0 = 0.70, 250.0
_Ppc0, _Tpc0 = pseudo_critical_properties(_g0)
_Tpr0 = (_t0 + 459.67) / _Tpc0
_z2000_ref = z_factor_DAK(2000.0 / _Ppc0, _Tpr0)
expect(z_2000, _z2000_ref, tol={"rel": 1e-6},
       name="z_2000 equals an independent z_factor_DAK call at 2000 psia")
expect(bg_2000, 0.02827 * _z2000_ref * (_t0 + 459.67) / 2000.0, tol={"rel": 1e-4},
       name="bg_2000 equals the closed-form Bg at 2000 psia")

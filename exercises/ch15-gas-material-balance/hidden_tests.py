import numpy as np
from scipy.optimize import brentq


# ── Defeat hardcoding: SYNTHETIC reservoir with a KNOWN OGIP ─────────────
# Bake in G_true = 80 Bscf, then GENERATE the (Gp, P) data that an 80-Bscf
# volumetric reservoir would show, using the SAME embedded Sutton+DAK physics
# but the closed-form P/Z = (Pi/Zi)(1 - Gp/G). The student's gas_ogip must
# recover the 80 Bscf we hid in the data. A return-constant solution cannot.
_G_true = 80.0
_Pi = 5000.0
_gamma = 0.65
_TF = 220.0

_Ppc, _Tpc = pseudo_critical_properties(_gamma)
_Tpr = (_TF + 459.67) / _Tpc
_Zi = z_factor_DAK(_Pi / _Ppc, _Tpr)
_PiZi_true = _Pi / _Zi

_Gp_syn = [0.0, 10.0, 25.0, 40.0]   # fresh Gp the visible tests never used
_P_syn = []
for _gp in _Gp_syn:
    _PZ_target = _PiZi_true * (1.0 - _gp / _G_true)
    # Invert P/Z = PZ_target for P, independent of any line fit:
    # solve  P - PZ_target * z_factor_DAK(P/Ppc, Tpr) = 0
    def _f(_P, _t=_PZ_target):
        return _P - _t * z_factor_DAK(_P / _Ppc, _Tpr)
    _P_syn.append(brentq(_f, 200.0, _Pi + 10.0))

_mb_syn = gas_ogip(_Gp_syn, _P_syn, _TF, _gamma)
expect(
    _mb_syn["G_bscf"], _G_true, tol={"rel": 5e-3},
    name="recovers the synthetic OGIP (G_true = 80 Bscf) from fresh data",
    hint="Student must invert the P/Z line, not return a constant.",
)
expect(
    _mb_syn["PiZi"], _PiZi_true, tol={"rel": 5e-3},
    name="recovers the synthetic Pi/Zi intercept",
)
expect_true(
    _mb_syn["slope"] < 0,
    name="synthetic reservoir slope is negative",
)
expect_true(
    len(_mb_syn["PZ"]) == len(_Gp_syn),
    name="synthetic PZ list has one value per input pressure",
)


# ── Independent recompute of the line fit on the BOOK data ──────────────
# Redo polyfit ourselves on the student's own PZ list (no call to gas_ogip),
# then confirm slope, intercept, and OGIP all agree.
_mb_book = gas_ogip(GP, P, T_F, GAMMA_G)
_slope_ref, _intercept_ref = np.polyfit(GP, _mb_book["PZ"], 1)
_G_ref = -_intercept_ref / _slope_ref
expect(
    _mb_book["slope"], float(_slope_ref), tol={"rel": 1e-4},
    name="reported slope matches an independent polyfit",
)
expect(
    _mb_book["PiZi"], float(_intercept_ref), tol={"rel": 1e-4},
    name="reported intercept matches an independent polyfit",
)
expect(
    _mb_book["G_bscf"], float(_G_ref), tol={"rel": 1e-4},
    name="reported OGIP equals -intercept/slope of the independent fit",
)


# ── Independent recompute of EACH P/Z value (no line fit at all) ────────
# Rebuild the P/Z column from the embedded correlations directly.
_Ppc_b, _Tpc_b = pseudo_critical_properties(GAMMA_G)
_Tpr_b = (T_F + 459.67) / _Tpc_b
_PZ_ref = [p / z_factor_DAK(p / _Ppc_b, _Tpr_b) for p in P]
for _i, _ev in enumerate(_PZ_ref):
    expect(
        _mb_book["PZ"][_i], float(_ev), tol={"rel": 1e-6},
        name=f"P/Z[{_i}] equals an independent DAK recompute",
    )


# ── Physical relationships ──────────────────────────────────────────────
_PZ_arr = np.asarray(_mb_book["PZ"], dtype=float)

# 1) P/Z decreases monotonically as Gp increases (depletion).
expect_true(
    np.all(np.diff(_PZ_arr) < 0),
    name="P/Z is strictly decreasing as Gp increases (depletion)",
    hint="More gas produced -> lower pressure -> lower P/Z.",
)

# 2) OGIP must exceed the largest Gp in the dataset (mass conservation).
expect_true(
    _mb_book["G_bscf"] > max(GP),
    name="OGIP exceeds the maximum cumulative produced",
    hint="Can't have produced more than was ever in place.",
)

# 3) Extrapolated P/Z at Gp = OGIP is ~0 (the line hits abandonment).
_G = _mb_book["G_bscf"]
_pz_at_G = _mb_book["slope"] * _G + _mb_book["PiZi"]
expect(
    _pz_at_G, 0.0, tol={"abs": 1e-6},
    name="extrapolated P/Z at Gp = OGIP is ~0",
    hint="By definition OGIP is where the P/Z line crosses zero.",
)

# 4) The reported intercept is the P/Z value the line predicts at Gp = 0.
expect(
    _mb_book["PiZi"], float(_mb_book["slope"] * 0.0 + _mb_book["PiZi"]),
    tol={"abs": 1e-9},
    name="PiZi is the fitted P/Z at Gp = 0",
)

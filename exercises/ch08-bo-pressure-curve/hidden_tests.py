import numpy as np
import matplotlib.pyplot as plt


# ── Independent definitional recompute (do NOT call the user's bo_curve) ─────
def _bo_ref(P_array, API, gamma_g, T_F, Rs_at_Pb, c_o=1.0e-5):
    P = np.asarray(P_array, dtype=float)
    gamma_o = 141.5 / (API + 131.5)
    exponent = 0.00091 * T_F - 0.0125 * API
    Pb = 18.2 * ((Rs_at_Pb / gamma_g) ** 0.83 * 10 ** exponent - 1.4)

    def _std_bo(Rs):
        F = Rs * np.sqrt(gamma_g / gamma_o) + 1.25 * T_F
        return 0.972 + 1.47e-4 * F ** 1.175

    Bo_pb = _std_bo(Rs_at_Pb)
    sat = _std_bo(Rs_at_Pb * (P / Pb))
    undersat = Bo_pb * np.exp(-c_o * (P - Pb))
    return np.where(P <= Pb, sat, undersat), Pb, Bo_pb


# The published grid must match the recompute element-wise (kills a hardcoded
# bo_rb_stb array).
_ref_grid, _pb_ref, _bopb_ref = _bo_ref(p_psia, API, gamma_g, T_F, Rs_at_Pb)
expect_true(np.allclose(np.asarray(bo_rb_stb, dtype=float), _ref_grid,
                        atol=1e-6),
            name="bo_rb_stb matches independent two-branch recompute")

# Pb recompute anchor.
expect(float(PB_PSIA), float(_pb_ref), tol={"abs": 1e-6},
       name="PB_PSIA matches Standing recompute")


# ── Recompute Bo at a single fresh pressure on each branch ───────────────────
# Below Pb (P=2000): saturated branch.
_one_sat, _, _ = _bo_ref(np.array([2000.0]), API, gamma_g, T_F, Rs_at_Pb)
expect(float(np.asarray(bo_curve([2000.0], API, gamma_g, T_F, Rs_at_Pb))[0]),
       float(_one_sat[0]), tol={"abs": 1e-6},
       name="bo_curve(2000) reproduces the saturated branch")

# Above Pb (P=4000): undersaturated branch.
_one_un, _, _ = _bo_ref(np.array([4000.0]), API, gamma_g, T_F, Rs_at_Pb)
expect(float(np.asarray(bo_curve([4000.0], API, gamma_g, T_F, Rs_at_Pb))[0]),
       float(_one_un[0]), tol={"abs": 1e-6},
       name="bo_curve(4000) reproduces the undersaturated branch")

# Right at Pb the two branches must agree (continuity = Bo_pb).
_at_pb = float(np.asarray(bo_curve([PB_PSIA], API, gamma_g, T_F, Rs_at_Pb))[0])
expect(_at_pb, float(_bopb_ref), tol={"abs": 1e-6},
       name="bo_curve(Pb) equals Bo_pb (branches meet at the bubble point)")


# ── Physical relationships, anchored on FRESH inputs ─────────────────────────
# The user's own curve must peak at Pb when called with a fresh pressure grid.
_fresh_P = np.concatenate([
    np.linspace(300.0, PB_PSIA, 25),
    np.linspace(PB_PSIA, 4200.0, 25)[1:],
])
_fresh_bo = np.asarray(bo_curve(_fresh_P, API, gamma_g, T_F, Rs_at_Pb),
                       dtype=float)
_imax = int(np.argmax(_fresh_bo))
expect(float(_fresh_P[_imax]), float(PB_PSIA), tol={"abs": 1e-6},
       name="bo_curve peaks exactly at Pb on a fresh grid")

# Bo at Pb must exceed Bo well below and well above it.
expect_true(_at_pb > float(np.asarray(
    bo_curve([1000.0], API, gamma_g, T_F, Rs_at_Pb))[0]),
    name="Bo(Pb) > Bo(1000 psia) - saturated oil swells toward Pb")
expect_true(_at_pb > float(np.asarray(
    bo_curve([4000.0], API, gamma_g, T_F, Rs_at_Pb))[0]),
    name="Bo(Pb) > Bo(4000 psia) - undersaturated oil compresses")

# A different fluid: a heavier crude (lower API) has a HIGHER bubble point at
# the same Rs, so its peak shifts right. Recompute Pb independently.
_, _pb_heavy, _ = _bo_ref(np.array([1.0]), 28.0, gamma_g, T_F, Rs_at_Pb)
_Pheavy = np.linspace(300.0, 4500.0, 60)
_bo_heavy = np.asarray(bo_curve(_Pheavy, 28.0, gamma_g, T_F, Rs_at_Pb),
                       dtype=float)
expect_true(_pb_heavy > PB_PSIA,
            name="lower-API (heavier) crude has a higher Pb")
# Its peak should be the grid point nearest the heavier Pb.
_ih = int(np.argmax(_bo_heavy))
expect(float(_Pheavy[_ih]),
       float(_Pheavy[int(np.argmin(np.abs(_Pheavy - _pb_heavy)))]),
       tol={"abs": 1e-6},
       name="heavier-crude Bo peaks at its (higher) bubble point")


# ── Figure inspection: a Bo curve plus a vertical Pb marker ──────────────────
expect_true(len(plt.get_fignums()) >= 1, name="a figure was created")
_ax = plt.gcf().get_axes()[0]
# axvline adds an extra Line2D, so the data curve + Pb marker => >= 2 lines.
expect_true(len(_ax.lines) >= 2,
            name="axes has the Bo curve and a vertical Pb marker (>=2 lines)",
            hint="ax.plot(p_psia, bo) then ax.axvline(PB_PSIA, ...).")

# One of the Line2D objects must be the vertical Pb marker: constant x at Pb.
_has_vline = False
for _ln in _ax.lines:
    _xd = np.asarray(_ln.get_xdata(), dtype=float)
    if _xd.size >= 2 and np.allclose(_xd, _xd[0]) and abs(_xd[0] - PB_PSIA) < 1.0:
        _has_vline = True
        break
expect_true(_has_vline, name="a vertical line marks Pb on the x-axis")

# Axes are labelled (x = pressure, y = Bo).
expect_true(len(_ax.get_xlabel()) > 0, name="x-axis is labelled")
expect_true(len(_ax.get_ylabel()) > 0, name="y-axis is labelled")

import numpy as np
import matplotlib.pyplot as plt


# ── Independent OOIP recompute at base (defeats a hardcoded 50e6) ────────
# Rebuild F and (Eo + Efw) straight from the embedded helper, drop t=0, and
# fit through the origin - must match ooip_for_params at the base inputs.
_F, _Eo, _, _Efw, _, _ = calculate_mbe_terms(
    P_psi, Np_stb, Gp_scf, Wp_stb, Bo, Bg, Rs, Bw,
    BOI, Bgi, Rsi, SWI, CW, CF, Pi)
_N_ref, _r2_ref = ooip_through_origin((_Eo + _Efw)[1:], _F[1:])
expect(ooip_for_params(CF, CW, SWI, BOI), float(_N_ref), tol={"rel": 1e-9},
       name="base OOIP matches an independent through-origin recompute")
expect_true(_r2_ref > 0.999,
            name="base case is a clean straight line (R^2 > 0.999)",
            hint="Above Pb the data is pure depletion; the H-O plot is linear.")

# ── Independent recompute of one tornado endpoint (defeats a hardcoded dict)
# cf high = 1.2 * CF, all else at base.
_cf_hi = ooip_for_params(CF * 1.20, CW, SWI, BOI)
_cf_lo = ooip_for_params(CF * 0.80, CW, SWI, BOI)
expect(tornado["cf"][0], _cf_lo, tol={"rel": 1e-9},
       name="tornado['cf'] low = OOIP at 0.8*cf")
expect(tornado["cf"][1], _cf_hi, tol={"rel": 1e-9},
       name="tornado['cf'] high = OOIP at 1.2*cf")

# ── ooip_for_params on a FRESH parameter set (defeats hardcoding) ────────
# Different rock/fluid: stiffer rock, fresher water, tighter Sw, slightly
# higher Boi. Recompute independently with the embedded helper.
_cf_f, _cw_f, _swi_f, _boi_f = 6.5e-6, 4.0e-6, 0.26, 1.315
_Ff, _Eof, _, _Efwf, _, _ = calculate_mbe_terms(
    P_psi, Np_stb, Gp_scf, Wp_stb, Bo, Bg, Rs, Bw,
    _boi_f, Bgi, Rsi, _swi_f, _cw_f, _cf_f, Pi)
_Nf_ref, _ = ooip_through_origin((_Eof + _Efwf)[1:], _Ff[1:])
expect(ooip_for_params(_cf_f, _cw_f, _swi_f, _boi_f), float(_Nf_ref), tol={"rel": 1e-9},
       name="fresh-params OOIP matches an independent helper recompute")

# ── Anchored physics: more rock+water expansion (Efw) strands the line ───
# With F fixed by Np*Bo, a larger Efw at fixed Eo makes (Eo + Efw) larger, so
# the through-origin slope (OOIP) falls. Hence raising cf LOWERS OOIP.
expect_true(ooip_for_params(CF * 1.20, CW, SWI, BOI)
            < ooip_for_params(CF * 0.80, CW, SWI, BOI),
            name="raising cf lowers OOIP (bigger Efw -> smaller slope)",
            hint="F is fixed; a larger Eo+Efw denominator shrinks the OOIP slope.")
# Same direction for cw - it enters Efw exactly like cf does (cw*Swi + cf).
expect_true(ooip_for_params(CF, CW * 1.20, SWI, BOI)
            < ooip_for_params(CF, CW * 0.80, SWI, BOI),
            name="raising cw lowers OOIP")

# ── The widest-swing parameter is identified and sorts first ─────────────
_order = sorted(tornado, key=lambda k: tornado[k][2], reverse=True)
expect(_order[0], "cf",
       name="cf sorts first (largest |swing|)")
expect_true(tornado["cf"][2] > tornado["swi"][2] > tornado["cw"][2],
            name="swing ordering: cf > swi > cw",
            hint="cw enters only through cw*Swi, the smallest lever.")
expect_true(tornado["cf"][2] > tornado["boi"][2],
            name="cf out-swings boi on this dataset")

# ── sensitivity() on a fresh base reproduces its own one-at-a-time sweep ──
_fresh_base = {"cf": _cf_f, "cw": _cw_f, "swi": _swi_f, "boi": _boi_f}
_fresh = sensitivity(_fresh_base)
expect_true({"cf", "cw", "swi", "boi"} <= set(_fresh),
            name="fresh sensitivity has all four keys")
for _k in ("cf", "cw", "swi", "boi"):
    _lo_ref = ooip_for_params(*[
        _fresh_base[p] * (0.80 if p == _k else 1.0) for p in ("cf", "cw", "swi", "boi")
    ])
    _hi_ref = ooip_for_params(*[
        _fresh_base[p] * (1.20 if p == _k else 1.0) for p in ("cf", "cw", "swi", "boi")
    ])
    expect(_fresh[_k][0], _lo_ref, tol={"rel": 1e-9},
           name=f"fresh {_k}: low = OOIP at 0.8*{_k}")
    expect(_fresh[_k][1], _hi_ref, tol={"rel": 1e-9},
           name=f"fresh {_k}: high = OOIP at 1.2*{_k}")
    expect(_fresh[_k][2], abs(_hi_ref - _lo_ref), tol={"rel": 1e-9},
           name=f"fresh {_k}: swing = |high - low|")

# ── The figure carries horizontal bars (tornado) ────────────────────────
from matplotlib.patches import Rectangle
_axes = plt.gcf().get_axes()
expect_true(any(sum(1 for p in ax.patches if isinstance(p, Rectangle)) >= 4 for ax in _axes),
            name="tornado figure has >= 4 horizontal bars",
            hint="One ax.barh per parameter.")

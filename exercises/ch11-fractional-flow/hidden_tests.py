import numpy as np


# ── Independent re-implementation of fractional flow + Welge front ───────
# Mirrors the embedded Corey/fractional_flow so a hardcoded dict cannot pass.
def _corey(Sw, Swi, Sor, kro_max=0.8, krw_max=0.3, no=2.0, nw=3.0):
    Sn = np.clip((Sw - Swi) / (1 - Swi - Sor), 0, 1)
    return kro_max * (1 - Sn) ** no, krw_max * Sn ** nw


def _fw(Sw, Swi, Sor, mu_o, mu_w, **kw):
    kro, krw = _corey(Sw, Swi, Sor, **kw)
    return (krw / mu_w) / (krw / mu_w + kro / mu_o + 1e-30)


def _welge_ref(Sw, fw, Swi):
    Sw = np.asarray(Sw, float)
    slope = np.asarray(fw, float) / (Sw - Swi + 1e-12)
    valid = Sw > Swi + 1e-9
    return float(Sw[int(np.argmax(np.where(valid, slope, -np.inf)))])


def _fw_f(Sw, fw, Swi):
    """Fractional flow at the Welge front saturation."""
    swf = _welge_ref(Sw, fw, Swi)
    return float(np.asarray(fw)[int(np.argmin(np.abs(np.asarray(Sw) - swf)))])


# ── welge_front on a hand-built profile with a KNOWN arg-max ─────────────
# Secant slopes fw/(Sw-Swi) peak at Sw = 0.4; the connate point is ignored.
_Sw_syn = np.array([0.2, 0.3, 0.4, 0.5, 0.6, 0.7])
_fw_syn = np.array([0.0, 0.30, 0.70, 0.78, 0.80, 0.81])
expect(welge_front(_Sw_syn, _fw_syn, 0.2), 0.4, tol={"abs": 1e-9},
       name="welge_front picks the Sw that maximises the secant slope",
       hint="argmax of fw / (Sw - Swi), ignoring the Sw == Swi point.")
# It must skip the divide-by-zero connate point, not blow up there.
expect_true(welge_front(_Sw_syn, _fw_syn, 0.2) > 0.2,
            name="welge_front ignores the connate-water point (no div-by-zero pick)")


# ── fw_curves matches an independent recompute on the SAME grid ──────────
_curves = fw_curves(M_LIST)
for _M in M_LIST:
    _ref = _fw(SW, SWI, SOR, _M * MU_W_CP, MU_W_CP)
    expect(np.asarray(_curves[_M]), _ref, tol={"abs": 1e-9},
           name=f"fw_curves[{_M}] equals fractional_flow(SW, ..., {_M}*MU_W_CP, MU_W_CP)")


# ── Independent Welge recompute on a DIFFERENT, finer grid ───────────────
# A hardcoded Sw_f cannot survive a re-derivation on its own grid.
_SWf = np.linspace(SWI, 1 - SOR, 1201)
for _M in M_LIST:
    _fwf = _fw(_SWf, SWI, SOR, _M * MU_W_CP, MU_W_CP)
    expect(welge_front(SW, _curves[_M], SWI), _welge_ref(_SWf, _fwf, SWI),
           tol={"abs": 0.01},
           name=f"front Sw_f at M={_M} matches a finer-grid recompute")


# ── Mobility-ratio ANCHOR: higher M -> lower front fw and lower Sw_f ──────
# This is the physical relationship the exercise is about: a worse mobility
# ratio gives a lower fractional flow at the front and earlier breakthrough.
_ff = {M: _fw_f(SW, _curves[M], SWI) for M in M_LIST}
expect_true(_ff[2] > _ff[10] > _ff[50],
            name="fractional flow at the front DROPS as M rises (worse sweep)",
            hint="Unfavourable mobility ratio -> water breaks through at lower fw.")
expect_true(front_by_M[2] > front_by_M[10] > front_by_M[50],
            name="front saturation Sw_f drops monotonically with M")


# ── FRESH well: brand-new M values + an independent Corey set ─────────────
# Same physics on inputs the learner never saw -> defeats per-case hardcoding.
_M_fresh = [3, 8, 40]
_fresh = fw_curves(_M_fresh)
expect(set(_fresh.keys()), set(_M_fresh),
       name="fw_curves handles a fresh M list")
for _M in _M_fresh:
    _ref = _fw(SW, SWI, SOR, _M * MU_W_CP, MU_W_CP)
    expect(np.asarray(_fresh[_M]), _ref, tol={"abs": 1e-9},
           name=f"fresh fw_curves[{_M}] matches an independent recompute")
_fresh_front = {M: welge_front(SW, _fresh[M], SWI) for M in _M_fresh}
expect_true(_fresh_front[3] > _fresh_front[8] > _fresh_front[40],
            name="fresh well: Sw_f still drops monotonically with M")
_fresh_ff = {M: _fw_f(SW, _fresh[M], SWI) for M in _M_fresh}
expect_true(_fresh_ff[3] > _fresh_ff[8] > _fresh_ff[40],
            name="fresh well: front fractional flow still drops with M")

# welge_front must work on a fresh grid with different Swi/Sor/Corey shape.
_Swi2, _Sor2 = 0.15, 0.25
_Sw2 = np.linspace(_Swi2, 1 - _Sor2, 601)
_fw_lo = _fw(_Sw2, _Swi2, _Sor2, 3 * 1.0, 1.0, no=2.5, nw=2.0)
_fw_hi = _fw(_Sw2, _Swi2, _Sor2, 25 * 1.0, 1.0, no=2.5, nw=2.0)
expect(welge_front(_Sw2, _fw_lo, _Swi2), _welge_ref(_Sw2, _fw_lo, _Swi2),
       tol={"abs": 1e-9}, name="welge_front matches reference on a fresh Corey/grid")
expect_true(welge_front(_Sw2, _fw_lo, _Swi2) > welge_front(_Sw2, _fw_hi, _Swi2),
            name="fresh Corey set: low M front sits above high M front")


# ── Plot actually carries the fw data (not empty / placeholder lines) ────
_ax = fig.get_axes()[0]
_data_lines = [ln for ln in _ax.lines if len(np.asarray(ln.get_ydata())) == NPTS]
expect_true(len(_data_lines) >= 3,
            name="three full-length fw curves are plotted")
# Every plotted curve must match one of the fw_curves arrays (order-independent).
_targets = [np.sort(np.asarray(_curves[M])) for M in M_LIST]
for _ln in _data_lines:
    _yd = np.sort(np.asarray(_ln.get_ydata(), float))
    expect_true(any(np.allclose(_yd, t, atol=1e-9) for t in _targets),
                name="each plotted curve is one of the fw_curves arrays")

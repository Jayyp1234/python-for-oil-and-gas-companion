import numpy as np

# The functions exist.
expect_true(callable(kr_curves), name="kr_curves is a function")
expect_true(callable(plot_kr_families), name="plot_kr_families is a function")

# curves_by_nw has one (kro, krw) entry per nw in NW_LIST.
expect(set(curves_by_nw.keys()), set(NW_LIST),
       name="curves_by_nw has one key per nw in [2, 3, 4]")

# Endpoints (exact): krw is 0 at connate water, kro is 0 at residual oil.
for _nw in NW_LIST:
    _kro, _krw = curves_by_nw[_nw]
    expect(float(_krw[0]), 0.0, tol={"abs": 1e-12},
           name=f"krw(SWI) = 0 for nw={_nw}",
           hint="At Sw = SWI the normalized saturation Sn = 0, so krw = 0.")
    expect(float(_kro[-1]), 0.0, tol={"abs": 1e-12},
           name=f"kro(1 - SOR) = 0 for nw={_nw}",
           hint="At Sw = 1 - SOR, Sn = 1, so (1 - Sn)**no = 0 and kro = 0.")

# krw reaches its endpoint KRW_MAX at Sw = 1 - SOR for every nw.
for _nw in NW_LIST:
    _kro, _krw = curves_by_nw[_nw]
    expect(float(_krw[-1]), KRW_MAX, tol={"abs": 1e-9},
           name=f"krw(1 - SOR) = KRW_MAX (0.3) for nw={_nw}",
           hint="At Sn = 1, krw = krw_max * 1**nw = krw_max regardless of nw.")

# Higher nw -> lower krw at a fixed interior saturation (sharper curvature).
_i = NPTS // 2                       # an interior Sw (Sn = 0.5)
_krw_at = {nw: float(curves_by_nw[nw][1][_i]) for nw in NW_LIST}
expect_true(_krw_at[2] > _krw_at[3] > _krw_at[4],
            name="at a fixed Sw, higher nw gives lower krw (2 > 3 > 4)",
            hint="krw = krw_max * Sn**nw with Sn < 1, so a larger exponent lowers it.")

# Recompute krw at one Sw for one nw straight from the Corey definition.
_Sw0 = float(SW[_i])
_Sn0 = (_Sw0 - SWI) / (1 - SWI - SOR)
_krw_ref = KRW_MAX * _Sn0 ** 3
expect(float(curves_by_nw[3][1][_i]), _krw_ref, tol={"rel": 1e-9},
       name="krw(Sw) for nw=3 matches krw_max * Sn**3")

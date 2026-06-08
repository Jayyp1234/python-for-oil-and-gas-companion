import numpy as np
from matplotlib.lines import Line2D


# ── Independent recompute of a whole krw curve (defeats hardcoding) ───────
# Rebuild krw for nw=4 straight from the Corey definition on the same SW grid
# and require the returned curve to match elementwise.
_Sn = np.clip((SW - SWI) / (1 - SWI - SOR), 0, 1)
_krw_ref4 = KRW_MAX * _Sn ** 4
_kro_ref4 = KRO_MAX * (1 - _Sn) ** NO
_kro4, _krw4 = curves_by_nw[4]
expect(np.asarray(_krw4, dtype=float), _krw_ref4, tol={"abs": 1e-9},
       name="krw curve for nw=4 matches krw_max * Sn**4 elementwise")
expect(np.asarray(_kro4, dtype=float), _kro_ref4, tol={"abs": 1e-9},
       name="kro curve for nw=4 matches kro_max * (1 - Sn)**2 elementwise")


# ── Call kr_curves on a FRESH set of exponents (different from NW_LIST) ───
_fresh_nw = [1.5, 2.5, 5.0]
_fresh = kr_curves(_fresh_nw)
expect(set(_fresh.keys()), set(_fresh_nw),
       name="fresh kr_curves has one key per requested nw")

# Endpoints still pinned for every fresh nw.
for _nw in _fresh_nw:
    _kro, _krw = _fresh[_nw]
    expect(float(_krw[0]), 0.0, tol={"abs": 1e-12},
           name=f"fresh nw={_nw}: krw(SWI) = 0")
    expect(float(_krw[-1]), KRW_MAX, tol={"abs": 1e-9},
           name=f"fresh nw={_nw}: krw(1 - SOR) = KRW_MAX")
    expect(float(_kro[-1]), 0.0, tol={"abs": 1e-12},
           name=f"fresh nw={_nw}: kro(1 - SOR) = 0")
    expect(float(_kro[0]), KRO_MAX, tol={"abs": 1e-9},
           name=f"fresh nw={_nw}: kro(SWI) = KRO_MAX")


# ── Physical anchor: the nw trend is monotone across the WHOLE interior ───
# At every interior saturation a larger nw must give a smaller (or equal) krw.
# Use the sorted-exponent stack and check krw decreases monotonically with nw
# at each grid point (not just one point) -- a sharper water curve sits below.
_sorted_nw = sorted(_fresh_nw)
_stack = np.vstack([np.asarray(_fresh[nw][1], dtype=float) for nw in _sorted_nw])
# Compare on the strict interior where Sn is in (0, 1); endpoints are tied.
_int = (SW > SWI + 1e-9) & (SW < 1 - SOR - 1e-9)
_diff = np.diff(_stack[:, _int], axis=0)        # higher-nw minus lower-nw rows
expect_true(bool(np.all(_diff <= 1e-12)),
            name="higher nw gives lower krw at every interior Sw (monotone)",
            hint="krw_max * Sn**nw is decreasing in nw whenever 0 < Sn < 1.")
# And the relationship is strict somewhere in the interior (curves truly differ).
expect_true(bool(np.any(_diff < -1e-6)),
            name="the krw families are genuinely distinct (strict somewhere)")

# kro is independent of nw: with no fixed, the oil curve is identical for all nw.
_kro_a, _ = _fresh[1.5]
_kro_b, _ = _fresh[5.0]
expect(np.asarray(_kro_a, dtype=float), np.asarray(_kro_b, dtype=float),
       tol={"abs": 1e-12},
       name="kro does not depend on nw (only no, held fixed)")


# ── Plot inspection: kro + krw line per nw on one axes (axes-only) ────────
_fig = plot_kr_families([2, 3, 4])
expect_true(hasattr(_fig, "get_axes"), name="plot_kr_families returned a Figure")
_axes = _fig.get_axes()
expect_true(len(_axes) >= 1, name="the figure has at least one axes")
_ax = _axes[0]
_lines = [ln for ln in _ax.lines if isinstance(ln, Line2D)]
# kro + krw for each of the three nw -> at least 6 plotted curves.
expect_true(len(_lines) >= 6,
            name="at least 2 lines per nw are drawn (kro and krw for nw=2,3,4)",
            hint="Plot both kro(Sw) and krw(Sw) for every nw in the list.")
expect_true(len(_ax.get_xlabel()) > 0, name="x-axis label set (Sw)")
expect_true(len(_ax.get_ylabel()) > 0, name="y-axis label set (kr)")
expect_true(len(_ax.get_title()) > 0, name="title set")

# Every plotted line stays within the physical kr envelope [0, max(endpoints)].
_kmax = max(KRO_MAX, KRW_MAX)
for ln in _lines:
    _yd = np.asarray(ln.get_ydata(), dtype=float)
    if _yd.size:
        expect_true(bool(_yd.min() >= -1e-9 and _yd.max() <= _kmax + 1e-9),
                    name="plotted kr values stay within [0, max endpoint]")

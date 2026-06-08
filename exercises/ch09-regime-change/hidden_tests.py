import numpy as np
from scipy.optimize import curve_fit

_t = np.asarray(t_months, dtype=float)
_q = np.asarray(q_bopd, dtype=float)

# ── 1) The provided series is genuinely the two-regime well ──────────────
# Rebuild it from the raw parameters so a hand-typed q_bopd cannot pass.
_q_ref = np.empty(60)
_q_ref[:36] = arps_hyperbolic(_t[:36], 2500.0, 0.10, 0.6)
_anchor = float(arps_hyperbolic(35.0, 2500.0, 0.10, 0.6))
for _i in range(36, 60):
    _q_ref[_i] = arps_hyperbolic(_t[_i] - 35.0, _anchor, 0.10 * 1.5, 0.6)
expect(float(np.max(np.abs(_q - _q_ref))), 0.0, tol={"abs": 1e-6},
       name="q_bopd matches the two-regime construction exactly")

# ── 2) Segmented fit recovers the TRUE post-break curvature ──────────────
# The post-break data is noise-free hyperbolic with b = 0.6, so curve_fit
# recovers the b-factor to well within 2%. (The fitted qi and Di re-anchor to
# the month-36 rate in local time, so we grade b and the EUR, not Di.)
_mask = _t >= 36
_tau = _t[_mask] - 36
_qseg = _q[_mask]
_popt, _ = curve_fit(arps_hyperbolic, _tau, _qseg,
                     p0=[_qseg[0], 0.1, 0.5],
                     bounds=([0.0, 1e-6, 1e-3], [1e7, 5.0, 0.999]),
                     maxfev=200000)
_qi_fit, _di_fit, _b_fit = _popt
expect(float(_b_fit), 0.6, tol={"rel": 0.02},
       name="segmented fit recovers post-break b = 0.6")
# The fitted qi pins to the month-36 rate (segment start, local time tau=0).
expect(float(_qi_fit), float(_q[36]), tol={"rel": 0.02},
       name="segmented fit qi pins to the month-36 rate")
# Recompute the EUR from the fitted params with the SAME function the learner used.
# eur_hyperbolic returns bopd*months; the reported EUR is in bbl (* DAYS_PER_MONTH).
_eur_seg_ref = eur_hyperbolic(_qi_fit, _di_fit, _b_fit, Q_ABANDON_BOPD) * 30.44
expect(float(eur_segmented_bbl), float(_eur_seg_ref), tol={"rel": 0.02},
       name="reported segmented EUR matches an independent post-break fit")

# ── 3) Single-fit b stays physical and its EUR is finite ─────────────────
# Recompute the single fit independently to anchor the reported value.
_popt_s, _ = curve_fit(arps_hyperbolic, _t, _q,
                       p0=[_q[0], 0.1, 0.5],
                       bounds=([0.0, 1e-6, 1e-3], [1e7, 5.0, 0.999]),
                       maxfev=200000)
_qi_s, _di_s, _b_s = _popt_s
expect_true(0.0 < _b_s < 1.0,
            name="single-fit b lands in (0, 1) so EUR is finite")
# eur_hyperbolic returns bopd*months; the reported EUR is in bbl (* DAYS_PER_MONTH).
_eur_single_ref = eur_hyperbolic(_qi_s, _di_s, _b_s, Q_ABANDON_BOPD) * 30.44
expect(float(eur_single_bbl), float(_eur_single_ref), tol={"rel": 0.02},
       name="reported single EUR matches an independent full-series fit")

# ── 4) Physical anchor: the gap is large and in the right direction ──────
# The single curve clings to the gentle early decline and over-states reserves.
expect_true(eur_single_bbl > eur_segmented_bbl,
            name="single EUR over-states the segmented EUR")
_rel_gap = abs(eur_single_bbl - eur_segmented_bbl) / eur_single_bbl
expect_true(_rel_gap > 0.05,
            name="single vs segmented EUR gap exceeds 5%",
            hint="A genuine regime change opens a material EUR gap.")

# ── 5) Re-run the whole pipeline on a FRESH well (different params) ──────
# OD-112: steeper base decline, larger break jump, later break month.
def _build(qi, Di, b, brk, mult, n=72):
    tt = np.arange(0, n, dtype=float)
    qq = np.empty(n)
    qq[:brk] = arps_hyperbolic(tt[:brk], qi, Di, b)
    a = float(arps_hyperbolic(float(brk - 1), qi, Di, b))
    for i in range(brk, n):
        qq[i] = arps_hyperbolic(tt[i] - (brk - 1), a, Di * mult, b)
    return tt, qq

_tf, _qf = _build(3200.0, 0.13, 0.7, 30, 1.6)
_es = fit_single(_tf, _qf)
_eg = fit_segmented(_tf, _qf, break_month=30)
expect_true(np.isfinite(_es) and np.isfinite(_eg),
            name="fresh well: both fits return finite EUR")
expect_true(_es > _eg,
            name="fresh well: single EUR still over-states segmented EUR")
expect_true(abs(_es - _eg) / _es > 0.05,
            name="fresh well: EUR gap still exceeds 5%")

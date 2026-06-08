import numpy as np
from scipy.optimize import curve_fit

# ── Independent recompute of the true-param EUR (defeats a hardcoded number) ─
# eur_hyperbolic returns bopd*months; reported EUR is in bbl (* DAYS_PER_MONTH).
_true_eur = float(
    eur_hyperbolic(TRUE_QI_BOPD, TRUE_DI_PER_MONTH, TRUE_B_FACTOR, Q_ABANDON_BOPD)
    * DAYS_PER_MONTH
)
expect(true_eur_bbl, _true_eur, tol={"rel": 1e-6},
       name="true_eur_bbl recomputed from the known params")
expect_true(_true_eur > Q_ABANDON_BOPD,
            name="true EUR exceeds the abandonment rate (b < 1, finite)")

# ── The 60-month fit recovers qi~2000, Di~0.12, b~0.70 (exact data -> <1%) ──
_t60 = np.asarray(t_months, dtype=float)
_q60 = np.asarray(q_bopd, dtype=float)
_popt, _ = curve_fit(
    arps_hyperbolic, _t60, _q60,
    p0=[_q60[0], 0.1, 0.5],
    bounds=([1e-6, 1e-9, 1e-6], [1e7, 10.0, 0.999]),
    maxfev=100000,
)
_qi_fit, _di_fit, _b_fit = _popt
expect(_qi_fit, TRUE_QI_BOPD, tol={"rel": 0.02}, name="60-month fit recovers qi ~ 2000")
expect(_di_fit, TRUE_DI_PER_MONTH, tol={"rel": 0.02}, name="60-month fit recovers Di ~ 0.12")
expect(_b_fit, TRUE_B_FACTOR, tol={"rel": 0.02}, name="60-month fit recovers b ~ 0.70")
expect_true(0.0 < _b_fit < 1.0, name="fitted b stays in (0, 1) so EUR is finite")

# EUR recomputed from the fitted params with the SAME eur_* function == truth.
_eur_from_fit = float(
    eur_hyperbolic(_qi_fit, _di_fit, _b_fit, Q_ABANDON_BOPD) * DAYS_PER_MONTH
)
expect(eur_by_n[60], _eur_from_fit, tol={"rel": 0.02},
       name="60-month EUR matches EUR recomputed from the fitted params")
expect(eur_by_n[60], _true_eur, tol={"rel": 0.02},
       name="60-month EUR matches the true-param EUR")

# ── Call the function on a FRESH clean well (different known truth) ──────────
# OML 58 OD-022: qi=1500, Di=0.08, b=0.55 - recover its EUR from any window.
# eur_by_length uses the default abandonment (20 bopd), so anchor against that.
_fqi, _fdi, _fb = 1500.0, 0.08, 0.55
_ft = np.arange(48)
_fq = arps_hyperbolic(_ft, _fqi, _fdi, _fb)
_fresh_true = float(eur_hyperbolic(_fqi, _fdi, _fb, 20.0) * DAYS_PER_MONTH)
_fresh = eur_by_length(_ft, _fq, [12, 24, 48])
for n in (12, 24, 48):
    expect(_fresh[n], fit_eur_for_length(_ft, _fq, n), tol={"rel": 1e-9},
           name=f"fresh well: eur_by_length[{n}] == fit_eur_for_length(...,{n})")
    expect(_fresh[n], _fresh_true, tol={"rel": 0.02},
           name=f"fresh well: {n}-month EUR recovers its true EUR")

# ── Anchored physical lesson: early forecasts are unreliable ────────────────
# On a NOISY history (5% scatter, fixed seed) a 12-month forecast strays
# much further from the truth than the full 60-month forecast does. This is
# the same student function fed realistic data - short windows over-trust the
# early steep decline and badly mis-estimate EUR.
_rng = np.random.default_rng(7)
_q_noisy = _q60 * (1.0 + _rng.normal(0.0, 0.05, size=_q60.shape))
_eur12_noisy = fit_eur_for_length(_t60, _q_noisy, 12, Q_ABANDON_BOPD)
_eur60_noisy = fit_eur_for_length(_t60, _q_noisy, 60, Q_ABANDON_BOPD)
_err12 = abs(_eur12_noisy - _true_eur)
_err60 = abs(_eur60_noisy - _true_eur)
expect_true(_err12 > _err60,
            name="noisy 12-month EUR error exceeds 60-month EUR error",
            hint="Early forecasts are unreliable: a short window over-trusts the "
                 "steep initial decline and mis-estimates EUR.")

# On the CLEAN data the convergence is monotone-or-flat in error: the full
# 60-month window is no worse than the 12-month window (both essentially exact).
_err12_clean = abs(eur_by_n[12] - _true_eur)
_err60_clean = abs(eur_by_n[60] - _true_eur)
expect_true(_err60_clean <= max(_err12_clean, 1e-3 * _true_eur),
            name="clean 60-month error is no worse than 12-month error")

import numpy as np

_t = np.asarray(t_months, dtype=float)
_q = np.asarray(q_bopd, dtype=float)

# ── The rate history is 60 monthly points starting at qi = 2500 bopd ─────
expect(len(_t), 60, name="t_months has 60 monthly points (0..59)")
expect(len(_q), 60, name="q_bopd has 60 monthly points")
expect(float(_t[0]), 0.0, tol={"abs": 1e-9}, name="t_months starts at month 0")
expect(float(_t[-1]), 59.0, tol={"abs": 1e-9}, name="t_months ends at month 59")
expect(float(_q[0]), 2500.0, tol={"abs": 1e-6}, name="q_bopd(0) = qi = 2500 bopd")

# ── The regime change: post-break decline is visibly steeper ─────────────
# Month-over-month fractional decline just before vs just after the break.
_pre = (_q[34] - _q[35]) / _q[34]
_post = (_q[36] - _q[37]) / _q[36]
expect_true(_post > 1.4 * _pre,
            name="post-break monthly decline is much steeper than pre-break",
            hint="At break_month=36 the effective decline jumps 50%.")

# ── Both fits return a finite, positive EUR ──────────────────────────────
expect_true(np.isfinite(eur_single_bbl) and eur_single_bbl > 0,
            name="fit_single returns a finite positive EUR",
            hint="A finite hyperbolic EUR needs the fitted b in (0, 1).")
expect_true(np.isfinite(eur_segmented_bbl) and eur_segmented_bbl > 0,
            name="fit_segmented returns a finite positive EUR")

# ── The headline lesson: the single fit over-states reserves ─────────────
expect_true(eur_single_bbl > eur_segmented_bbl,
            name="single-fit EUR exceeds segmented EUR",
            hint="Gentle early-life data anchors the single curve and inflates EUR.")
_rel_gap = abs(eur_single_bbl - eur_segmented_bbl) / eur_single_bbl
expect_true(_rel_gap > 0.05,
            name="single vs segmented EUR differ by more than 5%",
            hint="A real regime change opens a material gap between the two forecasts.")

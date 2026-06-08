import numpy as np


_DPM = 30.44  # bopd * months -> bbl (mirrors DAYS_PER_MONTH in the solution)


# ── Independent recompute of one EUR on a DIFFERENT grid ─────────────────
# Rebuild the Dmin=0.005 EUR from the raw modified_hyperbolic + trapz on a
# finer, independently-built grid so a hardcoded dict cannot pass. The window
# is large enough that q falls below q_abandon (abandonment-limited integral),
# and the bopd*months area is converted to bbl by * _DPM.
def _eur_ref(qi, Di, b, Dmin, q_abandon=10.0, t_max=3000, N=24001):
    t = np.linspace(0.0, float(t_max), N)
    q = modified_hyperbolic(t, qi, Di, b, Dmin)
    mask = q >= q_abandon
    return float(np.trapz(q[mask], t[mask]) * _DPM)


_ref_005 = _eur_ref(QI_BOPD, DI_PER_MONTH, B_FACTOR, 0.005)
expect(eur_by_dmin[0.005], _ref_005, tol={"rel": 0.03},
       name="EUR at Dmin=0.005 matches an independent trapz recompute")


# ── Call eur_modified directly with a FRESH abandonment rate ─────────────
# A lower abandonment rate keeps the well producing longer -> larger EUR.
_eur_qab50 = eur_modified(QI_BOPD, DI_PER_MONTH, B_FACTOR, 0.005, q_abandon=50.0)
_eur_qab10 = eur_modified(QI_BOPD, DI_PER_MONTH, B_FACTOR, 0.005, q_abandon=10.0)
expect_true(np.isfinite(_eur_qab50) and _eur_qab50 > 0,
            name="eur_modified returns a finite positive EUR for q_abandon=50")
expect_true(_eur_qab10 > _eur_qab50,
            name="lower abandonment rate gives higher EUR (q_ab 10 > q_ab 50)",
            hint="A lower q_abandon lets the long tail contribute more barrels.")


# ── Call compare_dmin on a FRESH b>1 well (different qi/Di/b/Dmin set) ────
_fqi, _fDi, _fb = 5000.0, 0.45, 1.25
_fresh = compare_dmin(_fqi, _fDi, _fb, [0.002, 0.004, 0.008])
expect(set(_fresh.keys()), {0.002, 0.004, 0.008},
       name="fresh-well compare_dmin has one key per Dmin")
expect_true(all(np.isfinite(v) and v > 0 for v in _fresh.values()),
            name="fresh-well modified EUR is finite and positive for every Dmin")
expect_true(_fresh[0.002] > _fresh[0.004] > _fresh[0.008],
            name="fresh well: lower Dmin -> higher EUR (monotonic)",
            hint="The Dmin -> EUR relationship is monotone decreasing for any well.")

# The fresh well's standard hyperbolic EUR is still nan (b = 1.25 >= 1).
expect_true(np.isnan(eur_hyperbolic(_fqi, _fDi, _fb, 10.0)),
            name="fresh well: standard hyperbolic EUR is nan (b >= 1)")


# ── Physical-relationship anchors on the rate profile ────────────────────
# 1) The modeled rate must be non-increasing in time (a well only declines).
#    Use a window long enough that q runs out below q_abandon for Dmin=0.005.
_t = np.linspace(0.0, 3000.0, 8001)
_q = modified_hyperbolic(_t, QI_BOPD, DI_PER_MONTH, B_FACTOR, 0.005)
expect_true(np.all(np.diff(_q) <= 1e-6),
            name="modeled rate is monotonically non-increasing",
            hint="Decline curves never increase with time.")
expect(float(_q[0]), QI_BOPD, tol={"rel": 1e-9},
       name="rate at t=0 equals qi (3000 bopd)")

# 2) Integrating the SAME profile must reproduce the booked EUR (the EUR is
#    really the area under modified_hyperbolic, not an arbitrary number). The
#    trapz area is in bopd*months; convert to bbl by * _DPM to match the report.
_mask = _q >= 10.0
_area = float(np.trapz(_q[_mask], _t[_mask]) * _DPM)
expect(eur_by_dmin[0.005], _area, tol={"rel": 0.03},
       name="booked EUR equals the trapz area under the rate curve")

# 3) The bounded EUR is finite where the closed-form hyperbolic was not:
#    the modified model turned an infinite integral into a real reserves number.
expect_true(all(np.isfinite(v) for v in eur_by_dmin.values())
            and np.isnan(eur_hyperbolic(QI_BOPD, DI_PER_MONTH, B_FACTOR, 10.0)),
            name="modified EUR is finite exactly where closed-form hyperbolic is nan")

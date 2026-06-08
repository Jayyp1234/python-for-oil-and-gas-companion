import numpy as np

# ── cumulative_production basics ─────────────────────────────────────────
_np = cumulative_production(t_months, q_bopd)
_np = np.asarray(_np, dtype=float)
expect(len(_np), len(t_months), name="Np has one cumulative point per sample")
expect(float(_np[0]), 0.0, tol={"abs": 1e-9}, name="cumulative starts at 0.0 bbl")
expect_true(bool(np.all(np.diff(_np) > 0)),
            name="cumulative Np strictly increases",
            hint="Each month adds a positive trapezoid of production.")

# Final cumulative matches an independent monthly-trapezoidal recompute.
# The trapezoid is in bopd·months, so * 30.44 day/month to compare in bbl.
_DPM = 30.44
_q = np.asarray(q_bopd, dtype=float)
_np_ref = np.concatenate([[0.0], np.cumsum((_q[:-1] + _q[1:]) / 2.0)]) * _DPM
expect(float(_np[-1]), float(_np_ref[-1]), tol={"rel": 0.02},
       name="final Np matches trapezoidal cumulative (bbl)")

# ── rate_cum_fit recovers -Di and qi/Di ──────────────────────────────────
_slope, _xint = rate_cum_fit(t_months, q_bopd)
expect(_slope, -di_per_month, tol={"rel": 0.05},
       name="fitted slope ≈ -Di (q = qi - Di·Np)",
       hint="For exponential decline q is linear in Np with slope -Di.")
expect(_xint, (qi_bopd / di_per_month) * _DPM, tol={"rel": 0.02},
       name="x-intercept ≈ (qi/Di)·30.44 (EUR down to q = 0, bbl)",
       hint="The fitted line hits q = 0 at Np = (qi/Di)·days_per_month.")

# Stored top-level results agree with the functions.
expect(float(slope), _slope, tol={"rel": 1e-9}, name="stored slope matches rate_cum_fit")
expect(float(x_intercept_bbl), _xint, tol={"rel": 1e-9},
       name="stored x_intercept_bbl matches rate_cum_fit")

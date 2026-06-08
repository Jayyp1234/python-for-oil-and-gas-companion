import numpy as np

# The two functions exist.
expect_true(callable(final_pavg), name="final_pavg is a function")
expect_true(callable(sweep), name="sweep is a function")

# pavg_by_dt has one entry per dt in DT_LIST.
expect(set(pavg_by_dt.keys()), set(DT_LIST),
       name="pavg_by_dt has one key per dt in [1, 10, 30, 90]")

# UNCONDITIONAL STABILITY: every dt - even the coarse 90-day step - returns a
# finite, PHYSICAL pressure strictly between the 1000 psi BHP and the 3000 psi
# initial pressure. An explicit scheme would have blown up; the implicit one
# never does.
expect_true(all(np.isfinite(v) for v in pavg_by_dt.values()),
            name="every dt gives a finite pressure (implicit is unconditionally stable)",
            hint="No NaN / no oscillation even at dt=90 - that is the point of implicit.")
expect_true(all(BHP_PSI < v < PI_PSI for v in pavg_by_dt.values()),
            name="every mean pressure is between BHP (1000) and Pi (3000) psi",
            hint="The field depletes from 3000 psi toward the 1000 psi BHP.")

# CONVERGENCE: the fine steps agree closely. |p(dt=1) - p(dt=10)| is only a few
# psi against an ~800 psi total drawdown.
expect_true(abs(pavg_by_dt[1] - pavg_by_dt[10]) < 15.0,
            name="fine steps converge: |p(dt=1) - p(dt=10)| < 15 psi",
            hint="As dt shrinks the answers stop moving - that is convergence.")

# A coarse step under-resolves the early transient and UNDER-depletes the field,
# so the mean pressure rises monotonically with dt -- stable, but less accurate.
expect_true(pavg_by_dt[1] < pavg_by_dt[10] < pavg_by_dt[30] < pavg_by_dt[90],
            name="coarser dt under-depletes: mean pressure increases with dt",
            hint="A big implicit step smears the early transient and reads high.")

# ACCURACY DEGRADES WITH COARSER dt: the 90-day step is noticeably off the
# converged (dt=1) answer, while staying perfectly finite and physical.
expect_true(abs(pavg_by_dt[90] - pavg_by_dt[1]) > 30.0,
            name="coarse dt=90 is stable but less accurate (> 30 psi off the dt=1 answer)",
            hint="Stable is not the same as accurate.")

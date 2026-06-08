import math

# Both functions exist.
expect_true(callable(cfl_limit), name="cfl_limit is a function")
expect_true(callable(steps_per_year_explicit), name="steps_per_year_explicit is a function")

# Chapter case: phi 0.2, mu 2, ct 1.5e-5, dx 100, k 100.
# dt_cfl = 0.2 * 2 * 1.5e-5 * 100**2 / (2 * 100 * 6.328e-3) = 0.04740834... days.
expect(dt_cfl_days, 0.04740834386852086, tol={"rel": 1e-9},
       name="CFL limit for the chapter case ~ 0.0474 days",
       hint="dt_cfl = phi*mu*ct*dx**2 / (2*k*ALPHA), ALPHA = 6.328e-3.")

# Independent recompute of cfl_limit on the SAME case (no hardcoding of 0.0474).
_expected = 0.2 * 2.0 * 1.5e-5 * 100.0 ** 2 / (2.0 * 100.0 * 6.328e-3)
expect(cfl_limit(0.2, 2.0, 1.5e-5, 100.0, 100.0), _expected, tol={"rel": 1e-9},
       name="cfl_limit recomputes the chapter case")

# That tiny step means thousands of explicit steps to cover one year.
expect(n_explicit, 7700, name="explicit needs 7700 steps/year for the chapter case",
       hint="ceil(365 / 0.0474...) = 7700.")

# Implicit covers the same year in 365 steps at dt = 1 day.
expect(n_implicit, 365, name="implicit takes 365 steps/year at dt = 1 day")

# The headline: explicit is far more expensive than implicit.
expect_true(n_explicit > n_implicit,
            name="explicit needs many more steps than implicit",
            hint="The CFL limit is a small fraction of a day, so 365/dt_cfl is huge.")

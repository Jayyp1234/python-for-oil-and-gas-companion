import numpy as np

# The two functions exist.
expect_true(callable(eur_modified), name="eur_modified is a function")
expect_true(callable(compare_dmin), name="compare_dmin is a function")

# Standard hyperbolic EUR is NOT a number for this b>1 well - that is the
# whole reason we need the modified model.
_std = eur_hyperbolic(QI_BOPD, DI_PER_MONTH, B_FACTOR, 10.0)
expect_true(np.isnan(_std),
            name="standard hyperbolic EUR is nan for b = 1.4 (it diverges)",
            hint="eur_hyperbolic guards b >= 1 and returns float('nan').")

# eur_by_dmin has one finite entry per Dmin in DMIN_LIST.
expect(set(eur_by_dmin.keys()), set(DMIN_LIST),
       name="eur_by_dmin has one key per Dmin in [0.003, 0.005, 0.01]")
expect_true(all(np.isfinite(v) for v in eur_by_dmin.values()),
            name="every modified EUR is a finite number",
            hint="The exponential tail at Dmin bounds the integral.")

# Lower terminal decline Dmin -> flatter tail -> higher EUR (monotonic).
expect_true(eur_by_dmin[0.003] > eur_by_dmin[0.005] > eur_by_dmin[0.01],
            name="lower Dmin gives higher EUR (0.003 > 0.005 > 0.01)",
            hint="A smaller terminal decline means a longer, flatter tail.")

# Reference magnitudes (bbl) for the OD-014 well. qi is in bopd and t/Di are per
# month, so the trapz area is in bopd*months; reported EUR = area * 30.44 day/mo.
# The window is large enough that q falls below q_abandon for every Dmin, so the
# integral is abandonment-limited (not cut off short).
expect(eur_by_dmin[0.003], 3109478.7, tol={"rel": 0.03}, name="EUR at Dmin=0.003 ~ 3.11M bbl")
expect(eur_by_dmin[0.005], 2610657.6, tol={"rel": 0.03}, name="EUR at Dmin=0.005 ~ 2.61M bbl")
expect(eur_by_dmin[0.01],  2024428.2, tol={"rel": 0.03}, name="EUR at Dmin=0.01 ~ 2.02M bbl")

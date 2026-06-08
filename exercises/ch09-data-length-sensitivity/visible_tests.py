# The two functions exist and the study dict is built for every length.
expect_true(callable(fit_eur_for_length), name="fit_eur_for_length is a function")
expect_true(callable(eur_by_length), name="eur_by_length is a function")
expect_true(isinstance(eur_by_n, dict), name="eur_by_n is a dict")
expect(sorted(eur_by_n), sorted(LENGTHS), name="eur_by_n has one entry per length")

# The true-param EUR (the target every forecast is chasing) ~ 1.27M bbl.
expect(true_eur_bbl, 41600.63 * DAYS_PER_MONTH, tol={"rel": 0.02},
       name="true_eur_bbl from known params (~1.27M bbl)")

# On clean (noise-free) data even the SHORT 12-month window recovers the EUR.
expect(eur_by_n[12], true_eur_bbl, tol={"rel": 0.02},
       name="12-month EUR matches the true EUR (clean data)",
       hint="A noise-free hyperbolic is exactly fittable from any window.")

# The FULL 60-month fit lands on the true EUR.
expect(eur_by_n[60], true_eur_bbl, tol={"rel": 0.02},
       name="60-month EUR matches the true EUR")

# Every forecast converges to the truth as data grows (all within 2%).
for n in LENGTHS:
    expect(eur_by_n[n], true_eur_bbl, tol={"rel": 0.02},
           name=f"{n}-month EUR is within 2% of the true EUR")

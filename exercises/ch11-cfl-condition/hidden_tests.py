import math

_ALPHA = 6.328e-3  # mirrors ALPHA in the solution


def _cfl_ref(phi, mu, ct, dx, k):
    """Independent reference recompute of the CFL limit (days)."""
    return phi * mu * ct * dx ** 2 / (2.0 * k * _ALPHA)


# ── Fresh inputs: a DIFFERENT reservoir than the chapter case ────────────
# A hardcoded 0.0474 / 7700 cannot pass these.
_fresh = dict(phi=0.28, mu=0.9, ct=8e-6, dx=40.0, k=350.0)
expect(cfl_limit(**_fresh), _cfl_ref(**_fresh), tol={"rel": 1e-9},
       name="cfl_limit matches an independent recompute on a fresh reservoir")

_fresh_steps = math.ceil(365.0 / _cfl_ref(**_fresh))
expect(steps_per_year_explicit(**_fresh), _fresh_steps,
       name="steps_per_year_explicit matches ceil(365/dt_cfl) on a fresh reservoir")
expect_true(isinstance(steps_per_year_explicit(**_fresh), int),
            name="steps_per_year_explicit returns an int",
            hint="math.ceil(...) returns an int.")


# ── Physical-relationship anchors ────────────────────────────────────────
# 1) dx enters as dx**2: halving dx quarters the CFL limit (factor ~4).
_base = cfl_limit(0.2, 2.0, 1.5e-5, 100.0, 100.0)
_half_dx = cfl_limit(0.2, 2.0, 1.5e-5, 50.0, 100.0)
expect(_base / _half_dx, 4.0, tol={"rel": 1e-9},
       name="halving dx shrinks the CFL limit by a factor of 4",
       hint="dt_cfl is proportional to dx**2.")

# 2) k is in the denominator: doubling k halves the CFL limit (factor ~2).
_double_k = cfl_limit(0.2, 2.0, 1.5e-5, 100.0, 200.0)
expect(_base / _double_k, 2.0, tol={"rel": 1e-9},
       name="doubling k shrinks the CFL limit by a factor of 2",
       hint="dt_cfl is inversely proportional to k.")

# 3) Higher permeability forces SMALLER explicit steps -> MORE steps/year.
_n_k100 = steps_per_year_explicit(0.2, 2.0, 1.5e-5, 100.0, 100.0)
_n_k200 = steps_per_year_explicit(0.2, 2.0, 1.5e-5, 100.0, 200.0)
expect_true(_n_k200 > _n_k100,
            name="more permeable rock needs more explicit steps/year",
            hint="A smaller CFL limit means more steps to cover the same year.")


# ── Consistency between the two functions and the chapter scalars ────────
expect(dt_cfl_days, _cfl_ref(0.2, 2.0, 1.5e-5, 100.0, 100.0), tol={"rel": 1e-9},
       name="dt_cfl_days is the chapter-case CFL limit")
expect(n_explicit, math.ceil(365.0 / dt_cfl_days),
       name="n_explicit equals ceil(365 / dt_cfl_days)")
expect_true(n_explicit > 365,
            name="explicit step count far exceeds the implicit 365",
            hint="dt_cfl is a small fraction of a day, so the count is in the thousands.")

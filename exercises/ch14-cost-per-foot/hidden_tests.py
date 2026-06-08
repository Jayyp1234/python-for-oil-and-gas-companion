import numpy as np


# ── (a) Independent recompute on FRESH params the visible tests never used ─
# Rebuild CPF from scratch (no call structure shared with cost_per_foot's body)
# for a different bit, trip, rig, ROP and decline. A 'return <constant>' dies here.
def _ref_cpf(F, bit_cost, trip_hours, spread_rate, rop0, decline):
    drill = (np.exp(decline * F) - 1.0) / (rop0 * decline)
    return (bit_cost + spread_rate * (trip_hours + drill)) / F


_F = 1500.0
_bc, _th, _sr, _r0, _d = 30000.0, 12.0, 300000 / 24, 60.0, 0.0005
_ref = _ref_cpf(_F, _bc, _th, _sr, _r0, _d)            # ~430.278 USD/ft
expect(cost_per_foot(_F, _bc, _th, _sr, _r0, _d), _ref, tol={"rel": 1e-6},
       name="fresh-param CPF matches an independent closed-form recompute",
       hint="CPF = (bit_cost + spread_rate*(trip_hours + drill_hours))/F.")

# A second fresh footage on the default bit, recomputed independently.
expect(cost_per_foot(3200.0, BIT_COST, TRIP_HOURS, SPREAD_RATE_PER_HR,
                     ROP0, DECLINE),
       _ref_cpf(3200.0, BIT_COST, TRIP_HOURS, SPREAD_RATE_PER_HR,
                ROP0, DECLINE),
       tol={"rel": 1e-6},
       name="fresh-footage CPF matches the independent recompute")


# ── (b) Independent optimum via the analytic first-order condition ────────
# d/dF of CPF = 0 has no call to optimal_footage. Setting the derivative to zero:
#   CPF(F) = A/F + (s/(r0*d))*(exp(d*F) - 1)/F + B/F, with the trip+bit fixed
#   cost K = bit_cost + spread_rate*trip_hours - spread_rate/(r0*d).
# Minimizing numerically on a fine 1-ft grid is a fully independent optimizer.
def _independent_optimum(bit_cost, trip_hours, spread_rate, rop0, decline):
    fine = np.arange(500.0, 8000.0, 1.0)
    cpf = (bit_cost
           + spread_rate * (trip_hours
                            + (np.exp(decline * fine) - 1.0) / (rop0 * decline))
           ) / fine
    k = int(np.argmin(cpf))
    return float(fine[k]), float(cpf[k])


_indep_F, _indep_cpf = _independent_optimum(
    BIT_COST, TRIP_HOURS, SPREAD_RATE_PER_HR, ROP0, DECLINE)
expect(f_opt, _indep_F, tol={"abs": 20.0},
       name="optimal footage matches an independent fine-grid optimizer")
expect(cpf_min, _indep_cpf, tol={"abs": 1.0},
       name="minimum CPF matches an independent fine-grid optimizer")

# The reported optimum is a true minimum of the student's own function.
expect(cpf_min,
       cost_per_foot(f_opt, BIT_COST, TRIP_HOURS, SPREAD_RATE_PER_HR,
                     ROP0, DECLINE),
       tol={"abs": 1e-6},
       name="cpf_min equals cost_per_foot evaluated at f_opt")


# ── (c) Physical / limiting relationships ────────────────────────────────
# Cheaper trips => trip more often => SHORTER optimal run.
_f_cheap, _ = optimal_footage(BIT_COST, 1.0, SPREAD_RATE_PER_HR, ROP0, DECLINE)
_f_dear, _ = optimal_footage(BIT_COST, 40.0, SPREAD_RATE_PER_HR, ROP0, DECLINE)
expect_true(_f_cheap < _f_dear,
            name="cheaper trip (1 hr) => shorter optimal run than a 40-hr trip",
            hint="When tripping is cheap you replace the bit sooner.")

# A faster-wearing bit (bigger decline) should be replaced sooner.
_f_slow_wear, _ = optimal_footage(BIT_COST, TRIP_HOURS, SPREAD_RATE_PER_HR,
                                  ROP0, 0.00035)
_f_fast_wear, _ = optimal_footage(BIT_COST, TRIP_HOURS, SPREAD_RATE_PER_HR,
                                  ROP0, 0.0007)
expect_true(_f_fast_wear < _f_slow_wear,
            name="faster-wearing bit (2x decline) => shorter optimal run",
            hint="A bit that dulls quickly is worth replacing sooner.")

# CPF is strictly positive everywhere on the grid (real costs, real footage).
_grid = np.arange(500.0, 8000.0, 50.0)
_cpf_grid = np.array([
    cost_per_foot(F, BIT_COST, TRIP_HOURS, SPREAD_RATE_PER_HR, ROP0, DECLINE)
    for F in _grid
])
expect_true(np.all(_cpf_grid > 0),
            name="CPF is strictly positive across the footage grid")

# The curve is genuinely U-shaped: the grid minimum is INTERIOR, not at an end.
_kmin = int(np.argmin(_cpf_grid))
expect_true(0 < _kmin < len(_cpf_grid) - 1,
            name="CPF curve has an interior minimum (U-shaped, not monotone)",
            hint="A 'return 2300' constant has no interior minimum to find.")
expect_true(_cpf_grid[0] > _cpf_grid[_kmin] and _cpf_grid[-1] > _cpf_grid[_kmin],
            name="both endpoints cost more than the interior minimum")

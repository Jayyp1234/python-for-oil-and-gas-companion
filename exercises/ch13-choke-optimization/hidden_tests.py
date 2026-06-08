import numpy as np


# ── Independent CLOSED-FORM recompute (does NOT call optimize_choke) ──────
# Invert the choke equation analytically. At the operating point the bean must
# pass exactly q_opt = q_ipr(p_down_min):
#   CD*(pi/4)*(d/12)^2 * sqrt(2*GC*(P_UP-p_down)*144/RHO) * 86400/5.615 = q_opt
# Solve for d:
#   d = 12 * sqrt( q_opt / ( CD*(pi/4)*sqrt(2*GC*(P_UP-p_down)*144/RHO)*86400/5.615 ) )
def _closed_form_d(p_down_min):
    q = J_IPR * (P_RES - p_down_min)                       # IPR supply, STB/d
    coeff = (CD * (np.pi / 4.0)
             * np.sqrt(2.0 * GC * (P_UP - p_down_min) * 144.0 / RHO)
             * 86400.0 / 5.615)                            # STB/d per (d_in^2/144)
    return 12.0 * np.sqrt(q / coeff)


# (a) Match the student's reported d_opt against the closed form at the floor.
_ref_d100 = _closed_form_d(P_DOWN_MIN)
expect(d_opt, _ref_d100, tol={"abs": 1e-4},
       name="d_opt matches an independent closed-form inversion of the choke eqn",
       hint="d = 12*sqrt(q_opt / (CD*(pi/4)*sqrt(2*GC*dP*144/RHO)*86400/5.615)).")
expect(q_opt, J_IPR * (P_RES - P_DOWN_MIN), tol={"abs": 1e-6},
       name="q_opt matches an independent IPR evaluation at the floor")


# (b) FRESH floor the visible tests never used: p_down_min = 200 psi.
# A 'return (0.364, 2800)' stub cannot pass this - the rate AND the bean change.
_d200, _q200 = optimize_choke(200.0)
expect(_q200, 2600.0, tol={"abs": 1e-6},
       name="fresh floor 200 psi: q_opt = q_ipr(200) = 2600 STB/d",
       hint="Higher floor -> less drawdown -> smaller supply.")
expect(_d200, _closed_form_d(200.0), tol={"abs": 1e-4},
       name="fresh floor 200 psi: d_opt matches the closed-form inversion")
# Sanity that the stub's 0.364 would be wrong here (the real value is ~0.3712).
expect_true(abs(_d200 - 0.364) > 1e-3,
            name="fresh floor 200 psi: optimal bean differs from the q=2800 case")


# (c) Physical relationships.
# A higher separator floor means less drawdown, hence a SMALLER optimal rate:
# q_opt must be monotone decreasing in p_down_min across {100, 200, 300}.
_q_floors = [optimize_choke(p)[1] for p in (100.0, 200.0, 300.0)]
expect_true(_q_floors[0] > _q_floors[1] > _q_floors[2],
            name="higher separator floor -> smaller optimal rate (q_opt decreasing)",
            hint="Less drawdown = less IPR supply.")
expect(_q_floors[0], 2800.0, tol={"abs": 1e-6}, name="floor 100 -> q_opt 2800")
expect(_q_floors[1], 2600.0, tol={"abs": 1e-6}, name="floor 200 -> q_opt 2600")
expect(_q_floors[2], 2400.0, tol={"abs": 1e-6}, name="floor 300 -> q_opt 2400")

# The constraint binds: at (d_opt, p_down_min) the choke capacity equals q_opt.
# This is the heart of "smallest bean that passes the rate" - capacity == demand.
for _p in (100.0, 200.0, 300.0):
    _d, _q = optimize_choke(_p)
    expect(q_choke(_d, _p), _q, tol={"abs": 1.0},
           name=f"constraint binds at floor {int(_p)} psi: q_choke(d_opt) == q_opt",
           hint="The optimum sits exactly on the choke-capacity curve.")

# Bracketing the optimum: a hair smaller chokes the well, a hair larger has
# spare capacity. This pins d_opt as the true crossing, not a fabricated value.
_d100, _q100 = optimize_choke(100.0)
expect_true(q_choke(_d100 * 0.99, 100.0) < _q100,
            name="bean 1% smaller falls below the IPR-limited rate")
expect_true(q_choke(_d100 * 1.01, 100.0) > _q100,
            name="bean 1% larger has spare capacity above the IPR-limited rate")

import numpy as np


# ── Fresh inputs the visible tests never used ─────────────────────────────
# Different P1, P2, L, and n than the embedded constants. A solution that
# returns the (1200,800,100,101) profile verbatim cannot pass this.
_x2, _p2 = pressure_profile(1500.0, 500.0, 50.0, 51)
expect_true(len(_x2) == 51 and len(_p2) == 51,
            name="fresh inputs: both arrays have n_points = 51")
expect(float(_p2[0]), 1500.0, tol={"abs": 1e-6},
       name="fresh inputs: inlet pressure = 1500 psia")
expect(float(_p2[-1]), 500.0, tol={"abs": 1e-6},
       name="fresh inputs: outlet pressure = 500 psia")

# ── Independent recompute (does NOT call pressure_profile) ────────────────
# Rebuild the closed-form profile from scratch over the same linspace and
# compare element-by-element. A linear-interpolation (wrong physics) profile
# would diverge from this by tens of psi at the interior nodes.
_P1f, _P2f, _Lf, _nf = 1500.0, 500.0, 50.0, 51
_x_ref = np.linspace(0.0, _Lf, _nf)
_p_ref = np.sqrt(_P1f**2 - (_P1f**2 - _P2f**2) * _x_ref / _Lf)
expect_true(np.allclose(np.asarray(_x2, dtype=float), _x_ref, atol=1e-9),
            name="fresh x grid matches an independent linspace")
expect_true(np.allclose(np.asarray(_p2, dtype=float), _p_ref, atol=1e-3),
            name="fresh profile matches an independent closed-form recompute",
            hint="P(x) = sqrt(P1**2 - (P1**2 - P2**2) * x / L).")

# ── Defining property: P**2 is EXACTLY linear in distance ─────────────────
# (P(x)**2 - P1**2) / x must be a single constant (= -(P1**2 - P2**2)/L) for
# every interior node. This is the signature that separates real gas flow from
# a straight-line pressure interpolation, which has constant dP/dx, NOT dP2/dx.
_xi = np.asarray(_x2, dtype=float)[1:]
_pi = np.asarray(_p2, dtype=float)[1:]
_slope = (_pi**2 - _P1f**2) / _xi
_slope_expected = -(_P1f**2 - _P2f**2) / _Lf   # = -40000
expect(float(_slope.max() - _slope.min()), 0.0, tol={"rel": 1e-6, "abs": 1e-3},
       name="P**2 is linear in x: the dP2/dx slope is constant across nodes",
       hint="A linear-in-P (wrong) profile fails this -- only P**2 is linear.")
expect(float(np.mean(_slope)), _slope_expected, tol={"rel": 1e-6},
       name="dP2/dx equals -(P1**2 - P2**2)/L")

# ── Strict monotonic decrease on the fresh profile ────────────────────────
expect_true(np.all(np.diff(_pi if False else np.asarray(_p2, dtype=float)) < 0),
            name="fresh profile is strictly decreasing inlet -> outlet")

# ── Convexity: the drop is STEEPER near the outlet than the inlet ─────────
# A square-root profile is convex, so |P[1]-P[0]| < |P[-1]-P[-2]|. A straight
# line would have these two first differences equal -- this check kills the
# linear-interpolation impostor.
_pf = np.asarray(_p2, dtype=float)
_inlet_drop = abs(_pf[1] - _pf[0])
_outlet_drop = abs(_pf[-1] - _pf[-2])
expect_true(_outlet_drop > _inlet_drop + 1e-6,
            name="pressure drop per node is steeper at the outlet (convex curve)",
            hint="sqrt(...) is convex; a linear profile would give equal drops.")

# ── Midpoint strictly exceeds the arithmetic mean (P1+P2)/2 ───────────────
_xm, _pm = pressure_profile(1200.0, 800.0, 100.0, 101)
_mid = float(np.asarray(_pm, dtype=float)[50])
expect_true(_mid > (1200.0 + 800.0) / 2.0 + 1e-6,
            name="midpoint pressure strictly above the linear average (1000 psi)")
# Independent closed-form value of that midpoint: sqrt((P1^2+P2^2)/2).
_mid_ref = float(np.sqrt((1200.0**2 + 800.0**2) / 2.0))
expect(_mid, _mid_ref, tol={"abs": 1e-3},
       name="midpoint matches sqrt((P1**2 + P2**2)/2) closed form")

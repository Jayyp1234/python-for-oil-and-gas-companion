import numpy as np


# ── Fresh rate: call run_pair with a DIFFERENT q the visible test never used ─
# A hardcoded (4000, 401.739, ...) cannot pass this.
_pavg2, _grad2, _prof2 = run_pair(200.0)
expect(_pavg2, PI_PSI, tol={"abs": 1.0},
       name="fresh q=200: mean pressure still pinned at Pi (mass balance)")
expect_true(_grad2 > 0 and _grad2 < 5000.0,
            name="fresh q=200: gradient is positive and physical (O(100) psi)")
expect_true(len(_prof2) == NX,
            name="fresh q=200: profile has NX cells")

# ── Linearity anchor: gradient scales with rate, mean does NOT ──────────
# In a linear single-phase system the steady gradient is proportional to q,
# so grad(350)/grad(200) must equal 350/200 to high precision -- an
# independent physical relationship a fabricated number cannot fake.
_pavg350, _grad350, _ = run_pair(350.0)
expect(_grad350 / _grad2, 350.0 / 200.0, tol={"rel": 1e-3},
       name="gradient is proportional to injection rate (350/200 ratio)",
       hint="Doubling the balanced rate doubles the pressure drop.")
expect(_pavg350, _pavg2, tol={"abs": 1e-6},
       name="mean pressure is identical for both rates (rate-independent)")

# ── Independent recompute: rebuild the linear system from scratch ───────
# Solve the same steady-ish problem with an independently coded transmissibility
# matrix (uniform k -> arithmetic == harmonic mean) and the rate source terms.
# This reproduces run_pair's profile without calling Reservoir1D's stepper.
def _independent_profile(q_stbd, days=730.0, dt_days=10.0):
    n = NX
    dx = LENGTH_FT / n
    area = WIDTH_FT * HEIGHT_FT
    vb = area * dx
    beta = 1.127e-3
    T = beta * K_MD * area / (MU_CP * dx)   # uniform-k face transmissibility
    C = vb * PHI * CT_PSI / (5.615 * dt_days)
    P = np.full(n, PI_PSI, float)
    src = np.zeros(n)
    src[0] = +q_stbd * BO
    src[-1] = -q_stbd * BO
    A = np.zeros((n, n))
    for i in range(n):
        tl = T if i > 0 else 0.0
        tr = T if i < n - 1 else 0.0
        A[i, i] = C + tl + tr
        if i > 0:
            A[i, i - 1] = -tl
        if i < n - 1:
            A[i, i + 1] = -tr
    for _ in range(int(days / dt_days)):
        P = np.linalg.solve(A, C * P + src)
    return P

_ref_prof = _independent_profile(350.0)
_ref_pavg = float(np.mean(_ref_prof))
_ref_grad = float(_ref_prof[0] - _ref_prof[-1])
expect(_pavg350, _ref_pavg, tol={"abs": 1e-6},
       name="mean pressure matches an independent linear-system solve")
expect(_grad350, _ref_grad, tol={"abs": 1e-3},
       name="gradient matches an independent linear-system solve")
expect_true(np.allclose(np.asarray(run_pair(350.0)[2]), _ref_prof, atol=1e-3),
            name="full profile matches the independent recompute")

# ── Physical-relationship anchors on the profile ────────────────────────
_pavg, _grad, _prof = run_pair(350.0)
_prof = np.asarray(_prof, dtype=float)

# 1) Pressure decreases monotonically from injector to producer.
expect_true(np.all(np.diff(_prof) <= 1e-9),
            name="pressure is monotonically non-increasing injector -> producer",
            hint="Flow runs downhill in pressure from the injector to the producer.")

# 2) The profile is antisymmetric about Pi: support above Pi at the inlet is
#    mirrored by drawdown below Pi at the outlet (mass balance again).
expect(_prof[0] - PI_PSI, PI_PSI - _prof[-1], tol={"abs": 1.0},
       name="overpressure at injector equals drawdown at producer (symmetry about Pi)")

# 3) Mass balance reframed: the mean of (P - Pi) is ~0.
expect(float(np.mean(_prof - PI_PSI)), 0.0, tol={"abs": 1.0},
       name="mean deviation from Pi is ~0 -- balanced voidage")

# 4) The gradient is genuinely the endpoint difference of the returned array.
expect(_grad, float(_prof[0] - _prof[-1]), tol={"abs": 1e-9},
       name="reported gradient equals P_profile[0] - P_profile[-1]")

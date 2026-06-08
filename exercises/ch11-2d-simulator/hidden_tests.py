import numpy as np
from scipy.sparse import diags, csr_matrix
from scipy.sparse.linalg import spsolve as _spsolve

_BETA = 1.127e-3  # mirrors BETA in the solution


# ── Fully independent reference solver (different assembly path) ─────────
# Builds the same 5-point system from scratch (banded diags instead of a
# per-cell lil_matrix loop) so a hardcoded / pre-baked field cannot pass.
def _ref_solve(nx, ny, length_ft=2000.0, width_ft=2000.0, height_ft=50.0,
               k_md=120.0, mu_cp=1.0, Bo=1.0,
               p_inj=4000.0, p_prod=1000.0, rw=0.354, skin=0.0):
    dx = length_ft / nx
    dy = width_ft / ny
    N = nx * ny
    Tx = _BETA * k_md * (dy * height_ft) / (mu_cp * Bo * dx)  # homogeneous
    Ty = _BETA * k_md * (dx * height_ft) / (mu_cp * Bo * dy)
    main = np.zeros(N)
    east = np.zeros(N - 1)      # +1 (x neighbour)
    west = np.zeros(N - 1)      # -1
    north = np.zeros(N - nx)    # +nx (y neighbour)
    south = np.zeros(N - nx)    # -nx
    for j in range(ny):
        for i in range(nx):
            p = j * nx + i
            d = 0.0
            if i > 0:
                d += Tx; west[p - 1] = -Tx
            if i < nx - 1:
                d += Tx; east[p] = -Tx
            if j > 0:
                d += Ty; south[p - nx] = -Ty
            if j < ny - 1:
                d += Ty; north[p] = -Ty
            main[p] = d
    A = diags([south, west, main, east, north], [-nx, -1, 0, 1, nx],
              format="lil")
    b = np.zeros(N)
    re = 0.2 * dx
    wi = 2.0 * np.pi * _BETA * k_md * height_ft / (mu_cp * Bo * (np.log(re / rw) + skin))
    inj = 0
    prod = nx * ny - 1
    A[inj, inj] += wi; b[inj] += wi * p_inj
    A[prod, prod] += wi; b[prod] += wi * p_prod
    return _spsolve(csr_matrix(A), b).reshape(ny, nx)


# ── 1. Match the independent solver on the default square grid ───────────
_ref = _ref_solve(NX, NY)
expect(P, _ref, tol={"rel": 1e-6, "abs": 1e-4},
       name="field matches an independently-assembled 5-point solve")


# ── 2. Fresh, NON-square, NON-default-BHP grid -> recompute & re-check ────
# Different nx, ny, viscosity, k, and well controls so nothing can be cached.
_nx2, _ny2 = 14, 14
_fresh = solve_2d(_nx2, _ny2, length_ft=1500.0, width_ft=1500.0,
                  height_ft=35.0, k_md=80.0, mu_cp=1.4, Bo=1.05,
                  p_inj_psi=5200.0, p_prod_psi=900.0)
_fresh_ref = _ref_solve(_nx2, _ny2, length_ft=1500.0, width_ft=1500.0,
                        height_ft=35.0, k_md=80.0, mu_cp=1.4, Bo=1.05,
                        p_inj=5200.0, p_prod=900.0)
expect(_fresh.shape, (_ny2, _nx2), name="fresh grid returns (ny, nx) shape")
expect(int(_fresh.size), _nx2 * _ny2,
       name="fresh grid system is nx*ny = 196 unknowns")
expect(_fresh, _fresh_ref, tol={"rel": 1e-6, "abs": 1e-4},
       name="fresh-grid field matches the independent solve")
expect_true(bool(np.all(np.isfinite(_fresh))),
            name="fresh-grid field is finite (no NaN)")


# ── 3. A rectangular (nx != ny) grid still solves and stays finite ───────
_rect = solve_2d(10, 16)
expect(_rect.shape, (16, 10), name="rectangular grid returns (ny, nx) = (16, 10)")
expect_true(bool(np.all(np.isfinite(_rect))),
            name="rectangular grid field is finite")


# ── Physical-relationship anchors ────────────────────────────────────────
# (a) Corner extremes: max at injector (0,0), min at producer (nx-1, ny-1),
#     and the whole field strictly between the two BHP controls.
expect(np.unravel_index(int(np.argmax(_fresh)), _fresh.shape), (0, 0),
       name="fresh field: max pressure at the injector corner")
expect(np.unravel_index(int(np.argmin(_fresh)), _fresh.shape),
       (_ny2 - 1, _nx2 - 1),
       name="fresh field: min pressure at the producer corner")
expect_true(float(_fresh.max()) < 5200.0 and float(_fresh.min()) > 900.0,
            name="fresh field lies strictly between producer and injector BHP")

# (b) Diagonal symmetry of the square homogeneous quarter-five-spot.
expect(_fresh, _fresh.T, tol={"rel": 1e-6, "abs": 1e-6},
       name="fresh square field is symmetric across the main diagonal")

# (c) Anti-diagonal monotonicity: marching from the injector corner to the
#     producer corner along the main diagonal, pressure must fall every step.
_diag = np.array([P[m, m] for m in range(NX)])
expect_true(bool(np.all(np.diff(_diag) < 0.0)),
            name="pressure decreases monotonically along the injector->producer diagonal",
            hint="Flow runs downhill in pressure from injector to producer.")

# (d) Raising the injector BHP must raise pressure everywhere (linear system,
#     monotone in the boundary control).
_hi = solve_2d(NX, NY, p_inj_psi=P_INJ_PSI + 500.0)
expect_true(bool(np.all(_hi >= P - 1e-6)) and float(_hi.max()) > float(P.max()),
            name="raising injector BHP raises the whole pressure field",
            hint="The steady solution is monotone in its boundary pressures.")

# (e) The center cell of the symmetric default case sits near the BHP midpoint
#     (equal Peaceman drops at both equal-strength corners).
_mid = 0.5 * (P_INJ_PSI + P_PROD_PSI)
expect(float(P[NY // 2, NX // 2]), _mid, tol={"rel": 0.05},
       name="center pressure is near the injector/producer BHP midpoint")

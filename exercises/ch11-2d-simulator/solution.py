import numpy as np
from scipy.sparse import lil_matrix, csr_matrix
from scipy.sparse.linalg import spsolve


# ── OML-58 quarter-five-spot pilot constants (do not edit) ───────────────
NX = 20               # grid cells in x
NY = 20               # grid cells in y
LENGTH_FT = 2000.0    # reservoir extent in x
WIDTH_FT = 2000.0     # reservoir extent in y
HEIGHT_FT = 50.0      # net pay thickness
K_MD = 120.0          # homogeneous permeability, md
MU_CP = 1.0           # fluid viscosity, cp
BO = 1.0              # formation volume factor, rb/stb
P_INJ_PSI = 4000.0    # injector bottomhole pressure (corner 0,0)
P_PROD_PSI = 1000.0   # producer bottomhole pressure (corner nx-1,ny-1)
RW_FT = 0.354         # wellbore radius
SKIN = 0.0            # mechanical skin
BETA = 1.127e-3       # Darcy field-unit constant


def _make_helpers(nx, ny, length_ft, width_ft, height_ft, k_md, mu_cp, Bo,
                  rw_ft, skin):
    """Return (idx, tx, ty, wi, dx) for a homogeneous nx-by-ny grid.

    idx(i, j) -> flat unknown index (column i along x, row j along y).
    tx(a, b) / ty(a, b) -> harmonic-mean transmissibility between two flat
    cell indices across an x- or y-face. wi(c) -> Peaceman well index at cell c.
    These mirror the verified 1D simulator (T = BETA*k*A/(mu*B*L)).
    """
    dx = length_ft / nx
    dy = width_ft / ny
    k = (np.full(nx * ny, k_md, float) if np.isscalar(k_md)
         else np.asarray(k_md, float).ravel())
    area_x = dy * height_ft     # face area normal to x-flow
    area_y = dx * height_ft     # face area normal to y-flow

    def idx(i, j):
        return j * nx + i

    def tx(a, b):
        kh = 2.0 * k[a] * k[b] / (k[a] + k[b])
        return BETA * kh * area_x / (mu_cp * Bo * dx)

    def ty(a, b):
        kh = 2.0 * k[a] * k[b] / (k[a] + k[b])
        return BETA * kh * area_y / (mu_cp * Bo * dy)

    def wi(c):
        re = 0.2 * dx
        return (2.0 * np.pi * BETA * k[c] * height_ft
                / (mu_cp * Bo * (np.log(re / rw_ft) + skin)))

    return idx, tx, ty, wi, dx


def solve_2d(nx, ny, length_ft=LENGTH_FT, width_ft=WIDTH_FT,
             height_ft=HEIGHT_FT, k_md=K_MD, mu_cp=MU_CP, Bo=BO,
             p_inj_psi=P_INJ_PSI, p_prod_psi=P_PROD_PSI,
             rw_ft=RW_FT, skin=SKIN):
    """Steady-state 2D pressure for a quarter-five-spot.

    Injector (high BHP) at cell (0,0); producer (low BHP) at (nx-1,ny-1).
    Assembles the N x N 5-point stencil (N = nx*ny) and solves A p = b once.
    Returns the pressure field as a 2D array p[j, i] (row=y, col=x).
    """
    idx, tx, ty, wi, _ = _make_helpers(nx, ny, length_ft, width_ft, height_ft,
                                       k_md, mu_cp, Bo, rw_ft, skin)
    N = nx * ny
    A = lil_matrix((N, N))
    b = np.zeros(N)

    # 5-point stencil: each in-grid neighbour adds -t off-diagonal and +t on
    # the diagonal. No source / no accumulation -> interior rows sum to zero.
    for j in range(ny):
        for i in range(nx):
            p = idx(i, j)
            diag = 0.0
            if i > 0:
                t = tx(p, idx(i - 1, j)); A[p, idx(i - 1, j)] = -t; diag += t
            if i < nx - 1:
                t = tx(p, idx(i + 1, j)); A[p, idx(i + 1, j)] = -t; diag += t
            if j > 0:
                t = ty(p, idx(i, j - 1)); A[p, idx(i, j - 1)] = -t; diag += t
            if j < ny - 1:
                t = ty(p, idx(i, j + 1)); A[p, idx(i, j + 1)] = -t; diag += t
            A[p, p] = diag

    # BHP wells (Peaceman): wi on the diagonal, wi*p_bhp on the RHS.
    inj = idx(0, 0)
    prod = idx(nx - 1, ny - 1)
    wi_i = wi(inj); A[inj, inj] += wi_i; b[inj] += wi_i * p_inj_psi
    wi_p = wi(prod); A[prod, prod] += wi_p; b[prod] += wi_p * p_prod_psi

    p = spsolve(csr_matrix(A), b)
    return p.reshape(ny, nx)


P = solve_2d(NX, NY)
print("field shape:", P.shape, "(should be (ny, nx))")
print("injector corner P[0,0]  =", round(float(P[0, 0]), 1), "psi")
print("producer corner P[-1,-1]=", round(float(P[-1, -1]), 1), "psi")
print("max-min:", round(float(P.max()), 1), "->", round(float(P.min()), 1), "psi")
print("diagonal symmetry |P - P.T| max:", float(np.abs(P - P.T).max()))

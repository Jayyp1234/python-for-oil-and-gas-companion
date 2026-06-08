import math

# ── CFL constants for the explicit diffusion scheme ──────────────────────
# The 6.328e-3 factor pairs with the implicit simulator's beta = 1.127e-3:
# it is the diffusivity constant in field units (md, cp, 1/psi, ft, days).
ALPHA = 6.328e-3        # field-unit diffusivity constant
DAYS_PER_YEAR = 365.0   # days the explicit scheme must cover in one year

# ── Chapter case: OML 58, the OD field ───────────────────────────────────
PHI = 0.2          # porosity (fraction)
MU_CP = 2.0        # oil viscosity (cp)
CT_PSI = 1.5e-5    # total compressibility (1/psi)
DX_FT = 100.0      # grid-cell length (ft)
K_MD = 100.0       # permeability (md)


def cfl_limit(phi, mu, ct, dx, k):
    """Explicit-scheme CFL time-step limit, in DAYS.

    dt_cfl = phi * mu * ct * dx**2 / (2 * k * ALPHA)

    Smaller cells (dx**2) and higher permeability both SHRINK the limit.
    """
    # TODO: return phi * mu * ct * dx**2 / (2.0 * k * ALPHA)
    pass


def steps_per_year_explicit(phi, mu, ct, dx, k):
    """Number of explicit steps needed to cover one year (DAYS_PER_YEAR).

    That is ceil(365.0 / cfl_limit(...)), returned as an int.
    """
    # TODO: return math.ceil(DAYS_PER_YEAR / cfl_limit(phi, mu, ct, dx, k))
    pass


# ── Chapter-case results ─────────────────────────────────────────────────
dt_cfl_days = None  # TODO: cfl_limit(PHI, MU_CP, CT_PSI, DX_FT, K_MD)
n_explicit = None   # TODO: steps_per_year_explicit(PHI, MU_CP, CT_PSI, DX_FT, K_MD)
n_implicit = None   # TODO: 365  (an implicit run at dt = 1 day covers a year in 365 steps)

print("CFL limit (days):", dt_cfl_days)
print("explicit steps/year:", n_explicit, "vs implicit steps/year:", n_implicit)

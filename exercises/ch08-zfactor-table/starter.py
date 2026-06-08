import numpy as np

# OML 58 associated gas + the screening grid the gas-accounting team uses.
GAMMA_G = 0.65
PRESSURES = range(500, 6001, 500)   # 500, 1000, ... 6000 psia
TEMPS_F = [150, 200, 250]           # degrees Fahrenheit


# ── Provided DAK machinery - do NOT modify or re-derive these ────────────
def pseudocritical_properties(gamma_g):
    Ppc = 756.8 - 131.0 * gamma_g - 3.6 * gamma_g ** 2
    Tpc = 169.2 + 349.5 * gamma_g - 74.0 * gamma_g ** 2
    return Ppc, Tpc


def z_factor_DAK(Ppr, Tpr, tol=1e-8, max_iter=100):
    A1, A2, A3, A4 = 0.3265, -1.0700, -0.5339, 0.01569
    A5, A6, A7, A8 = -0.05165, 0.5475, -0.7361, 0.1844
    A9, A10, A11 = 0.1056, 0.6134, 0.7210
    Z = 1.0
    for _ in range(max_iter):
        rho_r = 0.27 * Ppr / (Z * Tpr)
        c1 = A1 + A2 / Tpr + A3 / Tpr ** 3 + A4 / Tpr ** 4 + A5 / Tpr ** 5
        c2 = A6 + A7 / Tpr + A8 / Tpr ** 2
        c3 = A9 * (A7 / Tpr + A8 / Tpr ** 2)
        c4 = A10 * (1 + A11 * rho_r ** 2) * (rho_r ** 2 / Tpr ** 3) * np.exp(-A11 * rho_r ** 2)
        f = Z - 1 - c1 * rho_r - c2 * rho_r ** 2 + c3 * rho_r ** 5 - c4
        d_rho_dZ = -rho_r / Z
        df = (1 - c1 * d_rho_dZ - 2 * c2 * rho_r * d_rho_dZ + 5 * c3 * rho_r ** 4 * d_rho_dZ
              - A10 / Tpr ** 3 * d_rho_dZ * rho_r
              * (2 * rho_r * (1 + A11 * rho_r ** 2) - 2 * A11 * rho_r ** 3) * np.exp(-A11 * rho_r ** 2))
        Z_new = Z - f / df
        if abs(Z_new - Z) < tol:
            return Z_new
        Z = Z_new
    return Z


def z_factor(gamma_g, P_psia, T_F):
    Ppc, Tpc = pseudocritical_properties(gamma_g)
    return z_factor_DAK(P_psia / Ppc, (T_F + 460.0) / Tpc)


# ── Your work ─────────────────────────────────────────────────────────────
def z_table(pressures, temps_f):
    """dict (int P, int T) -> DAK Z at GAMMA_G over the P x T grid."""
    # TODO: loop pressures x temps_f, call z_factor(GAMMA_G, P, T)
    # TODO: key with (int(P), int(T))
    pass


def max_deviation(table):
    """Return the (P, T, Z) entry with the largest |Z - 1|."""
    # TODO: scan table.items(), pick the key with max abs(Z - 1)
    # TODO: return (P, T, Z)
    pass


z_grid = None   # TODO: z_table(PRESSURES, TEMPS_F)
worst = None    # TODO: max_deviation(z_grid)

print("grid points:", None if z_grid is None else len(z_grid))
print("most non-ideal corner (P, T, Z):", worst)

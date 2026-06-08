import numpy as np

# ── OML 58 dry-gas pool ──────────────────────────────────────────────────
GAS_SCF = 50e9        # 50 Bscf in place
GAMMA_G = 0.72        # gas specific gravity
T_F = 220.0           # reservoir temperature, deg F
PI_PSIA = 4500.0      # initial pressure, psia
P_DEPLETED_PSIA = 2000.0  # drawn-down pressure, psia


# ── Provided correlations - call them, don't re-derive ───────────────────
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


# ── Your work ────────────────────────────────────────────────────────────
def bg_rcf_scf(z_factor_val, T_F, P):
    """Gas formation volume factor (RCF/SCF). Bg = 0.02829 * Z * (T_F+460) / P."""
    # TODO: apply Bg = 0.02829 * Z * (T_F + 460) / P  (T in deg R)
    pass


def reservoir_volume_rcf(gas_scf, bg):
    """Reservoir cubic feet occupied by gas_scf standard cubic feet."""
    # TODO: gas_scf * bg
    pass


def analyze(gas_scf, gamma_g, T_F, P):
    """Return {"z", "bg", "res_volume_rcf"} for the gas pool at pressure P."""
    # TODO: z = z_factor(gamma_g, P, T_F); bg = bg_rcf_scf(z, T_F, P)
    # TODO: res = reservoir_volume_rcf(gas_scf, bg); return the dict
    pass


initial = None   # TODO analyze(GAS_SCF, GAMMA_G, T_F, PI_PSIA)
depleted = None  # TODO analyze(GAS_SCF, GAMMA_G, T_F, P_DEPLETED_PSIA)
expansion_ratio = None  # TODO depleted["bg"] / initial["bg"]

print("initial  :", initial)
print("depleted :", depleted)
print("expansion ratio:", expansion_ratio)

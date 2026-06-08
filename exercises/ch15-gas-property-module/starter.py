import numpy as np
import pandas as pd
from scipy.optimize import brentq


# ── Verified gas-PVT correlations from Chapter 15 (do not edit) ──────────
def pseudo_critical_properties(gas_sg):
    """
    Estimate pseudo-critical properties from gas specific gravity.
    Uses the Sutton (1985) correlations.

    Parameters
    ----------
    gas_sg : float
        Gas specific gravity (air = 1.0). Typical range: 0.55 to 0.90.

    Returns
    -------
    tuple
        (Ppc in psia, Tpc in deg R)
    """
    Ppc = 756.8 - 131.0 * gas_sg - 3.6 * gas_sg**2
    Tpc = 169.2 + 349.5 * gas_sg - 74.0 * gas_sg**2
    return Ppc, Tpc


def z_factor_DAK(Ppr, Tpr):
    """
    Calculate gas Z-factor using the Dranchuk-Abou-Kassem (1975)
    equation of state.

    This correlation fits the Standing-Katz chart with 11 empirical
    coefficients. Valid for 1.0 <= Tpr <= 3.0 and 0.2 <= Ppr <= 15.

    Parameters
    ----------
    Ppr : float
        Pseudo-reduced pressure (dimensionless).
    Tpr : float
        Pseudo-reduced temperature (dimensionless).

    Returns
    -------
    float
        Compressibility factor Z.
    """
    # DAK (1975) coefficients
    A1, A2, A3 = 0.3265, -1.0700, -0.5339
    A4, A5, A6 = 0.01569, -0.05165, 0.5475
    A7, A8 = -0.7361, 0.1844
    A9, A10, A11 = 0.1056, 0.6134, 0.7210

    def residual(rho_r):
        """DAK residual function. Z = 0.27 * Ppr / (rho_r * Tpr)"""
        Z = 0.27 * Ppr / (rho_r * Tpr)

        F = (
            A1 + A2/Tpr + A3/Tpr**3 + A4/Tpr**4 + A5/Tpr**5
        ) * rho_r + (
            A6 + A7/Tpr + A8/Tpr**2
        ) * rho_r**2 - A9 * (
            A7/Tpr + A8/Tpr**2
        ) * rho_r**5 + A10 * (
            1 + A11*rho_r**2
        ) * (rho_r**2 / Tpr**3) * np.exp(-A11*rho_r**2) + 1 - Z

        return F

    # Solve for reduced density
    rho_r = brentq(residual, 0.001, 5.0)
    Z = 0.27 * Ppr / (rho_r * Tpr)
    return Z


def gas_fvf(P_psia, T_F, Z):
    """Gas formation volume factor (rcf/scf -- reservoir ft^3 per scf).

    The 0.02827 constant gives reservoir CUBIC FEET per scf. For reservoir
    bbl/scf, divide by 5.615 (i.e. use 0.005035).
    """
    T_R = T_F + 459.67
    return 0.02827 * Z * T_R / P_psia


def gas_density(P_psia, T_F, Z, gas_sg):
    """Gas density (lb/ft3)."""
    T_R = T_F + 459.67
    return 2.7 * gas_sg * P_psia / (Z * T_R)


def gas_viscosity_lee(P_psia, T_F, Z, gas_sg):
    """
    Gas viscosity using Lee-Gonzalez-Eakin (1966) correlation.

    Returns viscosity in centipoise (cp).
    """
    T_R = T_F + 459.67
    Mg = 28.97 * gas_sg  # molecular weight
    rho_g = gas_density(P_psia, T_F, Z, gas_sg)  # lb/ft3
    rho_gcc = rho_g / 62.428  # convert to g/cc

    K = (9.4 + 0.02 * Mg) * T_R**1.5 / (209 + 19*Mg + T_R)
    X = 3.5 + 986/T_R + 0.01*Mg
    Y = 2.4 - 0.2*X

    return 1e-4 * K * np.exp(X * rho_gcc**Y)


def gas_compressibility(P_psia, T_F, Z, gas_sg, dP=10):
    """
    Gas isothermal compressibility cg (1/psi).
    Calculated numerically from Z(P).
    """
    Ppc, Tpc = pseudo_critical_properties(gas_sg)
    T_R = T_F + 459.67
    Tpr = T_R / Tpc

    Ppr_plus = (P_psia + dP) / Ppc
    Ppr_minus = (P_psia - dP) / Ppc

    try:
        Z_plus = z_factor_DAK(Ppr_plus, Tpr)
        Z_minus = z_factor_DAK(Ppr_minus, Tpr)
        dZ_dP = (Z_plus - Z_minus) / (2 * dP)
        cg = 1/P_psia - 1/Z * dZ_dP
    except (ValueError, RuntimeError):
        cg = 1/P_psia  # ideal gas approximation as fallback

    return cg


# ── Validation constants: 0.70-gravity gas at 250 deg F (do not edit) ────
GAMMA_G = 0.70             # gas specific gravity (air = 1.0)
T_F = 250.0               # reservoir temperature, deg F
P_RANGE = [2000.0, 4000.0, 6000.0]   # pressures, psia


def gas_property_table(P_range, T_F, gamma_g):
    """Build a gas-property table, one row per pressure.

    Columns (exact spelling/order):
        'P (psia)', 'Z', 'Bg (rcf/scf)', 'rho (lb/ft3)', 'mu (cp)', 'cg (1/psi)'
    """
    # TODO: Ppc, Tpc = pseudo_critical_properties(gamma_g)
    # TODO: T_R = T_F + 459.67
    # TODO: Tpr = T_R / Tpc
    # TODO: build one dict per pressure P in P_range with keys:
    #       'P (psia)'     -> P
    #       'Z'            -> z_factor_DAK(P / Ppc, Tpr)
    #       'Bg (rcf/scf)' -> gas_fvf(P, T_F, Z)
    #       'rho (lb/ft3)' -> gas_density(P, T_F, Z, gamma_g)
    #       'mu (cp)'      -> gas_viscosity_lee(P, T_F, Z, gamma_g)
    #       'cg (1/psi)'   -> gas_compressibility(P, T_F, Z, gamma_g)
    # TODO: return pd.DataFrame(rows)
    pass


# TODO: props = gas_property_table(P_RANGE, T_F, GAMMA_G)
# TODO: z_2000 = float(props.loc[0, "Z"])
# TODO: bg_2000 = float(props.loc[0, "Bg (rcf/scf)"])
# TODO: rho_4000 = float(props.loc[1, "rho (lb/ft3)"])
props = None
z_2000 = None
bg_2000 = None
rho_4000 = None

print("Z @ 2000 psia   :", z_2000)
print("Bg @ 2000 psia  :", bg_2000, "rcf/scf")
print("rho @ 4000 psia :", rho_4000, "lb/ft3")

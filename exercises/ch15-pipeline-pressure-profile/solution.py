import numpy as np


# ── Verified General Flow Equation for gas pipeline capacity (do not edit) ──
def pipeline_capacity_general(P1, P2, D_in, L_miles, gamma_g, T_avg_F,
                               Z_avg, efficiency=0.92):
    """
    General Flow Equation for gas pipeline capacity.

    Parameters
    ----------
    P1 : float
        Inlet pressure (psia).
    P2 : float
        Outlet pressure (psia).
    D_in : float
        Pipe internal diameter (inches).
    L_miles : float
        Pipeline length (miles).
    gamma_g : float
        Gas specific gravity.
    T_avg_F : float
        Average gas temperature (deg F).
    Z_avg : float
        Average compressibility factor.
    efficiency : float
        Pipeline efficiency factor (0 to 1).

    Returns
    -------
    float
        Flow rate (MMscf/day).
    """
    Tb = 520  # base temperature, deg R (60 deg F)
    Pb = 14.73  # base pressure, psia
    T_avg_R = T_avg_F + 459.67

    # Assume fully turbulent friction factor (Weymouth approximation)
    f = 0.032 / (D_in**(1/3))

    q_scfd = 77.54 * (Tb/Pb) * (
        (P1**2 - P2**2) * D_in**5 /
        (f * gamma_g * T_avg_R * Z_avg * L_miles)
    )**0.5

    return q_scfd * efficiency / 1e6  # convert to MMscf/day


# ── Pipeline constants (do not edit) ─────────────────────────────────────
P1 = 1200.0       # inlet pressure, psia
P2 = 800.0        # outlet pressure, psia
L_MILES = 100.0   # pipeline length, miles
N_POINTS = 101    # a node every mile, 0..100
D_IN = 24.0       # pipe internal diameter, inches (for the capacity check)
GAMMA_G = 0.65    # gas specific gravity
T_AVG_F = 80.0    # average gas temperature, deg F
Z_AVG = 0.92      # average compressibility factor


def pressure_profile(P1, P2, L_miles, n_points):
    """Pressure at every node along a horizontal gas pipeline.

    In steady flow with constant rate, P**2 is LINEAR in distance, so
        P(x) = sqrt(P1**2 - (P1**2 - P2**2) * x / L_miles).
    Returns (x_array, P_array), both length n_points:
      x_array = numpy.linspace(0, L_miles, n_points)  -- miles from the inlet
      P_array = local pressure at each node (psia)
    """
    x = np.linspace(0, L_miles, n_points)
    P = np.sqrt(P1**2 - (P1**2 - P2**2) * x / L_miles)
    return x, P


x_mi, p_psia = pressure_profile(P1, P2, L_MILES, N_POINTS)
p_mid = float(p_psia[50])    # pressure at mile 50
p_at_25 = float(p_psia[25])  # pressure at mile 25

# The whole line carries one constant capacity end to end (sanity context).
q_line = pipeline_capacity_general(P1, P2, D_IN, L_MILES, GAMMA_G, T_AVG_F, Z_AVG)

print("nodes:", len(x_mi))
print("P at inlet / outlet (psia):", (float(p_psia[0]), float(p_psia[-1])))
print("P at mile 50 (psia):", p_mid, "  linear-average would be:", (P1 + P2) / 2)
print("P at mile 25 (psia):", p_at_25)
print("constant line capacity (MMscf/day):", round(q_line, 2))

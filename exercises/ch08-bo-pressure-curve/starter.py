import numpy as np
import matplotlib.pyplot as plt

# ── Embedded PVT correlations (Standing) - do not modify ────────────────────
def api_to_sg(API):
    return 141.5 / (API + 131.5)


def standing_bubble_point(Rs, gamma_g, T_F, API):
    exponent = 0.00091 * T_F - 0.0125 * API
    return 18.2 * ((Rs / gamma_g) ** 0.83 * 10 ** exponent - 1.4)


def standing_Bo(Rs, gamma_g, gamma_o, T_F):
    F = Rs * np.sqrt(gamma_g / gamma_o) + 1.25 * T_F
    return 0.972 + 1.47e-4 * F ** 1.175


# ── OML 58 crude ────────────────────────────────────────────────────────────
API = 35.0
gamma_g = 0.70
T_F = 200.0
Rs_at_Pb = 650.0          # scf/STB dissolved at the bubble point
C_O_PER_PSI = 1.0e-5      # undersaturated oil compressibility

# Bubble point for this fluid - used to anchor the pressure grid.
PB_PSIA = standing_bubble_point(Rs_at_Pb, gamma_g, T_F, API)

# Pressure grid (psia). Built so that Pb is one of the grid points, so the
# curve's maximum lands exactly on the bubble-point pressure.
_below = np.linspace(200.0, PB_PSIA, 40)
_above = np.linspace(PB_PSIA, 4500.0, 40)[1:]
p_psia = np.concatenate([_below, _above])


def bo_curve(P_array, API, gamma_g, T_F, Rs_at_Pb):
    """Two-branch Bo(P): saturated below Pb, undersaturated above Pb.

    Returns a NumPy array of Bo (RB/STB) for each pressure in P_array.
    """
    # TODO: gamma_o = api_to_sg(API); Pb = standing_bubble_point(...)
    # TODO: Bo_pb = standing_Bo(Rs_at_Pb, gamma_g, gamma_o, T_F)
    # TODO: saturated branch (P <= Pb): Rs(P) = Rs_at_Pb*(P/Pb);
    #       Bo = standing_Bo(Rs(P), gamma_g, gamma_o, T_F)
    # TODO: undersaturated branch (P > Pb): Bo = Bo_pb*exp(-C_O_PER_PSI*(P-Pb))
    # TODO: combine with np.where(P <= Pb, saturated, undersaturated)
    pass


bo_rb_stb = None  # TODO: bo_curve(p_psia, API, gamma_g, T_F, Rs_at_Pb)

# TODO: figure of Bo (y) vs p_psia (x), labels + title, axvline at PB_PSIA

print("Pb (psia):", PB_PSIA)
print("Bo array:", bo_rb_stb)

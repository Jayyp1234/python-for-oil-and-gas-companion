import numpy as np

# ── OML 58 new-discovery data (separator test + initial conditions) ──────
API = 29.0          # oil API gravity, degrees
GAMMA_G = 0.82      # gas specific gravity (air = 1)
T_F = 195.0         # reservoir temperature, deg F
PI_PSIA = 4800.0    # initial reservoir pressure, psia
RS_SCF_STB = 480.0  # initial solution GOR, scf/STB


# ── PVT correlations (provided - do not edit) ────────────────────────────
def api_to_sg(API):
    return 141.5 / (API + 131.5)


def standing_bubble_point(Rs, gamma_g, T_F, API):
    exponent = 0.00091 * T_F - 0.0125 * API
    return 18.2 * ((Rs / gamma_g) ** 0.83 * 10 ** exponent - 1.4)


def standing_Bo(Rs, gamma_g, gamma_o, T_F):
    F = Rs * np.sqrt(gamma_g / gamma_o) + 1.25 * T_F
    return 0.972 + 1.47e-4 * F ** 1.175


def beggs_robinson_dead_oil(T_F, API):
    Y = 10 ** (3.0324 - 0.02023 * API)
    X = Y * T_F ** (-1.163)
    return 10 ** X - 1


def beggs_robinson_live_oil(mu_od, Rs):
    A = 10.715 * (Rs + 100) ** (-0.515)
    B = 5.44 * (Rs + 150) ** (-0.338)
    return A * mu_od ** B


# ── Your task ────────────────────────────────────────────────────────────
def characterize(API, gamma_g, T_F, Pi, Rs):
    """One-call new-discovery fluid summary -> dict."""
    # TODO: gamma_o = api_to_sg(API)
    # TODO: pb_psia = standing_bubble_point(Rs, gamma_g, T_F, API)
    # TODO: bo_at_pb = standing_Bo(Rs, gamma_g, gamma_o, T_F)
    # TODO: mu_od = beggs_robinson_dead_oil(T_F, API)
    #       mu_at_pb = beggs_robinson_live_oil(mu_od, Rs)
    # TODO: state = "undersaturated" if Pi > pb_psia else "saturated"
    # TODO: undersaturation_psi = Pi - pb_psia
    # TODO: return the dict with all six keys
    pass


report = None          # TODO: characterize(API, GAMMA_G, T_F, PI_PSIA, RS_SCF_STB)
discovery_state = None  # TODO: report["state"]

print("characterization:", report)
print("reservoir state:", discovery_state)

import numpy as np
import matplotlib.pyplot as plt

# OML 58 appraisal crudes: same gas gravity, temperature, and Rs at Pb.
GAMMA_G = 0.75
T_F = 180.0          # reservoir temperature, °F
RS_AT_PB = 500.0     # solution GOR at the bubble point, scf/STB
API_LIST = [20, 32, 45]  # heavy, medium, light


def beggs_robinson_dead_oil(T_F, API):
    """Dead-oil (gas-free) viscosity, cp."""
    Y = 10 ** (3.0324 - 0.02023 * API)
    X = Y * T_F ** (-1.163)
    return 10 ** X - 1


def beggs_robinson_live_oil(mu_od, Rs):
    """Live-oil (gas-saturated) viscosity from dead-oil viscosity, cp."""
    A = 10.715 * (Rs + 100) ** (-0.515)
    B = 5.44 * (Rs + 150) ** (-0.338)
    return A * mu_od ** B


def viscosity_by_api(api_list, T_F, Rs):
    """For each API -> {mu_dead_cp, mu_live_cp, reduction_pct}."""
    # TODO: for each API compute mu_dead via beggs_robinson_dead_oil(T_F, API)
    # TODO: compute mu_live via beggs_robinson_live_oil(mu_dead, Rs)
    # TODO: reduction_pct = (mu_dead - mu_live) / mu_dead * 100
    # TODO: return a dict keyed by the API value
    pass


# TODO: build the profile across API_LIST at T_F and RS_AT_PB
profile = None

# TODO (optional): plot mu_live_cp vs API, label both axes.

print("viscosity profile:", profile)

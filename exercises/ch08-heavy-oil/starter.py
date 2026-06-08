import numpy as np

# Reservoir temperature for the western OML 58 screening fan (deg F).
T_F = 150.0

# Standard API screening fan: 10 (tar) up to 40 (light).
API_LIST = [10, 15, 20, 25, 30, 35, 40]

# Cold-flow primary-production screening limit (cp).
COLD_FLOW_LIMIT_CP = 50.0


def beggs_robinson_dead_oil(T_F, API):
    """Beggs & Robinson dead-oil viscosity mu_od (cp): no dissolved gas."""
    Y = 10 ** (3.0324 - 0.02023 * API)
    X = Y * T_F ** (-1.163)
    return 10 ** X - 1


def dead_visc_by_api(api_list, T_F):
    """Return {API: mu_od_cp} for each API in api_list at temperature T_F."""
    # TODO: build a dict mapping each API to beggs_robinson_dead_oil(T_F, API)
    pass


def first_api_below(threshold_cp, api_list, T_F):
    """Lowest API whose mu_od < threshold_cp; None if none clear it."""
    # TODO: walk api_list from lightest? no -- from lowest API upward.
    # Return the smallest API whose dead-oil viscosity is below threshold_cp,
    # or None if every crude is at/above the threshold.
    pass


visc_by_api = None      # TODO: dead_visc_by_api(API_LIST, T_F)
pumpable_api = None     # TODO: first_api_below(COLD_FLOW_LIMIT_CP, API_LIST, T_F)

print("dead-oil viscosity by API (cp):", visc_by_api)
print("heaviest crude under 50 cp limit -> API:", pumpable_api)

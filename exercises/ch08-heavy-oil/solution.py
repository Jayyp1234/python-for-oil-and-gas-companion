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
    return {api: float(beggs_robinson_dead_oil(T_F, api)) for api in api_list}


def first_api_below(threshold_cp, api_list, T_F):
    """Lowest API whose mu_od < threshold_cp; None if none clear it."""
    for api in sorted(api_list):
        if beggs_robinson_dead_oil(T_F, api) < threshold_cp:
            return api
    return None


visc_by_api = dead_visc_by_api(API_LIST, T_F)
pumpable_api = first_api_below(COLD_FLOW_LIMIT_CP, API_LIST, T_F)

print("dead-oil viscosity by API (cp):", visc_by_api)
print("heaviest crude under 50 cp limit -> API:", pumpable_api)

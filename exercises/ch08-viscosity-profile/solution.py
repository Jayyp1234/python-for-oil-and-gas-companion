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
    out = {}
    for api in api_list:
        mu_dead_cp = float(beggs_robinson_dead_oil(T_F, api))
        mu_live_cp = float(beggs_robinson_live_oil(mu_dead_cp, Rs))
        reduction_pct = (mu_dead_cp - mu_live_cp) / mu_dead_cp * 100.0
        out[api] = {
            "mu_dead_cp": mu_dead_cp,
            "mu_live_cp": mu_live_cp,
            "reduction_pct": reduction_pct,
        }
    return out


profile = viscosity_by_api(API_LIST, T_F=T_F, Rs=RS_AT_PB)

apis = list(profile.keys())
mu_live = [profile[a]["mu_live_cp"] for a in apis]

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(apis, mu_live, marker="o", color="darkred",
        label="Live oil viscosity")
ax.set_xlabel("API gravity (°API)")
ax.set_ylabel("Live oil viscosity (cp)")
ax.set_title("OML 58 - live oil viscosity vs API gravity")
ax.grid(True, alpha=0.3)
ax.legend()
plt.tight_layout()
plt.show()

print("viscosity profile:", profile)

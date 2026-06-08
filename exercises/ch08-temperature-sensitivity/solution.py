import numpy as np

# ── OML 58 representative medium crude ───────────────────────────────────
API = 30.0          # oil gravity, degrees API
GAMMA_G = 0.78      # gas specific gravity (air = 1)
RS_SCF_STB = 500.0  # solution gas-oil ratio, scf/STB

# Reservoir temperatures to sweep: 100, 120, ... 300 degF
temps_f = list(range(100, 301, 20))


def standing_bubble_point(Rs, gamma_g, T_F, API):
    """Standing (1947) bubble-point pressure, psia."""
    exponent = 0.00091 * T_F - 0.0125 * API
    return 18.2 * ((Rs / gamma_g) ** 0.83 * 10 ** exponent - 1.4)


def pb_vs_temperature(temps_f, Rs, gamma_g, API):
    """Map each reservoir temperature (degF) to its bubble point (psia)."""
    return {T: float(standing_bubble_point(Rs, gamma_g, T, API))
            for T in temps_f}


pb_by_temp = pb_vs_temperature(temps_f, RS_SCF_STB, GAMMA_G, API)

# Optional (not graded): plot Pb vs T with axis labels and a title.
import matplotlib.pyplot as plt
_t = list(pb_by_temp.keys())
_pb = [pb_by_temp[t] for t in _t]
plt.figure()
plt.plot(_t, _pb, marker="o")
plt.xlabel("Reservoir temperature (degF)")
plt.ylabel("Bubble point Pb (psia)")
plt.title("Standing bubble point vs. temperature - OML 58 crude")

print("temperatures (degF):", temps_f)
print("bubble point by temperature (psia):", pb_by_temp)

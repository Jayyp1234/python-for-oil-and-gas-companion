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
    # TODO: build a dict {T: standing_bubble_point(Rs, gamma_g, T, API)}
    # TODO: iterate temps_f; keys are the temperatures, values are floats
    pass


# TODO: call pb_vs_temperature once and store the dict here
pb_by_temp = None

# Optional (not graded): plot Pb vs T with axis labels and a title.

print("temperatures (degF):", temps_f)
print("bubble point by temperature (psia):", pb_by_temp)

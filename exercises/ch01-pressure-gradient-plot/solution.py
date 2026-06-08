import numpy as np
import matplotlib.pyplot as plt

depths = np.linspace(0, 12000, 13)

pressure_8_5  = 0.052 *  8.5 * depths
pressure_10_5 = 0.052 * 10.5 * depths
pressure_14_0 = 0.052 * 14.0 * depths

fig, ax = plt.subplots(figsize=(6, 7))
ax.plot(pressure_8_5,  depths, "o-", label="8.5 ppg (light water-based)")
ax.plot(pressure_10_5, depths, "s-", label="10.5 ppg (standard)")
ax.plot(pressure_14_0, depths, "d-", label="14.0 ppg (high-density invert)")

ax.invert_yaxis()
ax.set_xlabel("Hydrostatic pressure (psi)")
ax.set_ylabel("True vertical depth (ft)")
ax.set_title("Pressure-depth profiles for three candidate mud weights")
ax.legend(loc="lower right")
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

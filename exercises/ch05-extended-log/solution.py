import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)
depth = np.linspace(7000, 7500, 250)
in_sand = (depth >= 7200) & (depth <= 7350)

gr  = np.where(in_sand, 30, 110) + np.random.normal(0, 6, depth.size)
rt  = np.where(in_sand, 50, 2.0) * np.exp(np.random.normal(0, 0.2, depth.size))
phi = np.where(in_sand, 0.22, 0.08) + np.random.normal(0, 0.02, depth.size)
sw  = np.where(in_sand, 0.20, 0.80) + np.random.normal(0, 0.04, depth.size)
sw  = np.clip(sw, 0, 1)

fig, axes = plt.subplots(1, 4, figsize=(12, 9), sharey=True)

axes[0].plot(gr, depth, color="#2E8B57", linewidth=0.8)
axes[0].set_xlabel("GR (gAPI)")
axes[0].set_xlim(0, 150)
axes[0].set_title("Gamma Ray")

axes[1].plot(rt, depth, color="#CC4444", linewidth=0.8)
axes[1].set_xscale("log")
axes[1].set_xlabel("RT (ohm·m)")
axes[1].set_xlim(0.2, 200)
axes[1].set_title("Deep Resistivity")

axes[2].plot(phi, depth, color="#4682B4", linewidth=0.8)
axes[2].set_xlabel("Porosity (v/v)")
axes[2].set_xlim(0, 0.4)
axes[2].set_title("Porosity")

# Track 4: Sw with green hydrocarbon fill between Sw and 1.0
axes[3].plot(sw, depth, color="black", linewidth=0.8)
axes[3].fill_betweenx(depth, sw, 1.0, color="green", alpha=0.3, label="HC-filled pore")
axes[3].set_xlabel("Sw (v/v)")
axes[3].set_xlim(0, 1)
axes[3].set_title("Water Saturation")
axes[3].legend(loc="lower left", fontsize=8)

axes[0].invert_yaxis()        # all axes share y, so inverting once flips them all
axes[0].set_ylabel("Depth (ft)")

for ax in axes:
    ax.grid(True, alpha=0.2)

fig.suptitle("Four-track petrophysical log - GR / RT / φ / Sw",
             fontweight="bold", y=1.01)
plt.tight_layout()
plt.show()

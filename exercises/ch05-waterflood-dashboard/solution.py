import numpy as np
import matplotlib.pyplot as plt

t = np.arange(0, 36)

# Synthetic data
oil_rate    = 1500 * np.exp(-0.04 * t)
water_rate  = 200 + 50 * t + 30 * np.sin(t / 3)
water_cut   = water_rate / (oil_rate + water_rate)

cum_oil       = np.cumsum(oil_rate * 30)        # bbl
cum_water_inj = np.cumsum((1800 + 80 * t) * 30) # bbl

inj_a = 1800 + 80 * t  + 50 * np.sin(t / 4)
inj_b = 1500 + 60 * t  + 30 * np.cos(t / 5)
inj_c = 2000 + 40 * t  + 70 * np.sin(t / 6 + 1)

fig, axes = plt.subplots(2, 2, figsize=(14, 9))

# Panel 1: dual y-axis
ax1 = axes[0, 0]
ax1.plot(t, oil_rate, "C2-", label="Oil rate (bopd)")
ax1.set_xlabel("Month")
ax1.set_ylabel("Oil rate (bopd)", color="C2")
ax1b = ax1.twinx()
ax1b.plot(t, water_rate, "C0-", label="Water rate (bwpd)")
ax1b.set_ylabel("Water rate (bwpd)", color="C0")
ax1.set_title("Oil & water rate")

# Panel 2: water cut with economic limit
ax2 = axes[0, 1]
ax2.plot(t, water_cut, "C3-", label="Water cut")
ax2.axhline(0.90, color="black", linestyle="--", label="Economic limit (0.90)")
ax2.set_xlabel("Month"); ax2.set_ylabel("Water cut")
ax2.set_ylim(0, 1)
ax2.set_title("Water cut over time")
ax2.legend()

# Panel 3: cum_oil vs cum_water_inj
ax3 = axes[1, 0]
ax3.plot(cum_water_inj / 1e6, cum_oil / 1e6, "C1-")
ax3.set_xlabel("Cumulative water injected (MMbbl)")
ax3.set_ylabel("Cumulative oil produced (MMbbl)")
ax3.set_title("Sweep efficiency: cum oil vs cum water injected")
ax3.grid(True, alpha=0.3)

# Panel 4: three injectors
ax4 = axes[1, 1]
ax4.plot(t, inj_a, label="INJ-A")
ax4.plot(t, inj_b, label="INJ-B")
ax4.plot(t, inj_c, label="INJ-C")
ax4.set_xlabel("Month"); ax4.set_ylabel("Injection rate (bwpd)")
ax4.set_title("Injection rates by well")
ax4.legend()

fig.suptitle("Waterflood Surveillance Dashboard", fontweight="bold")
plt.tight_layout()
plt.show()

import numpy as np
import matplotlib.pyplot as plt

t_surface_f = 80
gradient_f_per_ft = 0.014

depths     = np.arange(0, 15001, 500)                  # 0, 500, ..., 15000  (31 pts)
temps_f    = t_surface_f + gradient_f_per_ft * depths
temps_c    = (temps_f - 32) * 5 / 9
depth_300f = (300 - t_surface_f) / gradient_f_per_ft   # analytic inverse

# Plot
fig, ax = plt.subplots(figsize=(6, 7))
ax.plot(temps_f, depths, "o-", color="#CC4444", label="Temperature (°F)")

ax.axhline(depth_300f, color="#888", linestyle="--", linewidth=1,
           label=f"300 °F threshold  (≈ {depth_300f:,.0f} ft)")

ax.invert_yaxis()
ax.set_xlabel("Temperature (°F)")
ax.set_ylabel("True vertical depth (ft)")
ax.set_title("Geothermal profile - Niger Delta well "
             "(Tₛ = 80 °F, Gᴛ = 1.4 °F/100 ft)")
ax.legend(loc="lower left")
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

print(f"BHT at TD (15,000 ft):  {temps_f[-1]:.0f} °F  ({temps_c[-1]:.1f} °C)")
print(f"300 °F reached at:       {depth_300f:,.0f} ft")

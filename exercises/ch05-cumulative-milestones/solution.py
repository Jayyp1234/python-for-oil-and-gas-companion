import numpy as np
import matplotlib.pyplot as plt

months = np.arange(0, 36)
rate = 1500 * np.exp(-0.04 * months)

cum_stb = np.cumsum(rate * 30)
month_100k = int(np.argmax(cum_stb >= 100_000))
month_250k = int(np.argmax(cum_stb >= 250_000))

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(months, cum_stb / 1000, color="#2E8B57", linewidth=2, label="Cumulative oil")
ax.fill_between(months, 0, cum_stb / 1000, alpha=0.1, color="#2E8B57")

for milestone, month in [("100 kSTB", month_100k), ("250 kSTB", month_250k)]:
    ax.axvline(month, color="#888", linestyle="--", linewidth=1)
    ax.text(month + 0.3, ax.get_ylim()[1] * 0.05, milestone,
            rotation=90, fontsize=9, color="#666")

ax.set_xlabel("Month")
ax.set_ylabel("Cumulative oil (kSTB)")
ax.set_title("Cumulative production with milestones")
ax.grid(True, alpha=0.3)
ax.legend()
plt.tight_layout()
plt.show()

import numpy as np
import matplotlib.pyplot as plt

qi = 1000
t = np.arange(0, 37)

q_gentle     = qi * np.exp(-0.02 * t)
q_moderate   = qi * np.exp(-0.05 * t)
q_aggressive = qi * np.exp(-0.10 * t)

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

for ax in axes:
    ax.plot(t, q_gentle,     label="Gentle (Di=0.02/mo)")
    ax.plot(t, q_moderate,   label="Moderate (Di=0.05/mo)")
    ax.plot(t, q_aggressive, label="Aggressive (Di=0.10/mo)")
    ax.set_xlabel("Month")
    ax.set_ylabel("Oil rate (bbl/day)")
    ax.legend()
    ax.grid(True, alpha=0.3)

axes[0].set_title("Linear scale")
axes[1].set_yscale("log")
axes[1].set_title("Semi-log scale")

fig.suptitle("Decline-rate comparison - linear vs semi-log", fontweight="bold")
plt.tight_layout()
plt.show()

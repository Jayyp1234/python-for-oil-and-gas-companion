import numpy as np
import matplotlib.pyplot as plt

np.random.seed(13)
phi_a  = np.random.normal(0.22, 0.03, 30)
perm_a = 10 ** np.random.normal(2.3, 0.35, 30)
phi_b  = np.random.normal(0.13, 0.03, 30)
perm_b = 10 ** np.random.normal(0.7, 0.35, 30)

fig, ax = plt.subplots(figsize=(6, 5))
ax.scatter(phi_a, perm_a, color="#2E8B57", alpha=0.75, label="Zone A - clean sandstone")
ax.scatter(phi_b, perm_b, color="#CC4444", alpha=0.75, label="Zone B - silty sandstone")

ax.set_yscale("log")
ax.set_xlabel("Porosity (v/v)")
ax.set_ylabel("Permeability (mD)")
ax.set_title("Porosity-Permeability crossplot")
ax.grid(True, which="both", alpha=0.25)
ax.legend()
plt.tight_layout()
plt.show()

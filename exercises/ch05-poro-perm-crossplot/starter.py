import numpy as np
import matplotlib.pyplot as plt

np.random.seed(13)

# Zone A: clean sandstone
phi_a  = np.random.normal(0.22, 0.03, 30)
perm_a = 10 ** np.random.normal(2.3, 0.35, 30)   # ~200 mD geometric mean

# Zone B: silty sandstone
phi_b  = np.random.normal(0.13, 0.03, 30)
perm_b = 10 ** np.random.normal(0.7, 0.35, 30)   # ~5 mD geometric mean

# TODO: scatter both zones, log y-scale, labels + legend
# fig, ax = plt.subplots(figsize=(6, 5))
# ax.scatter(phi_a, perm_a, label="Zone A - clean sandstone", ...)
# ax.scatter(phi_b, perm_b, label="Zone B - silty sandstone", ...)
# ax.set_yscale("log")
# ax.set_xlabel(...); ax.set_ylabel(...); ax.set_title(...); ax.legend()
# plt.show()

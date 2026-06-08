import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)
depth = np.linspace(7000, 7500, 250)

# Sand zone between 7200 and 7350 ft is the hydrocarbon-bearing pay zone.
in_sand = (depth >= 7200) & (depth <= 7350)

gr  = np.where(in_sand, 30, 110) + np.random.normal(0, 6, depth.size)
rt  = np.where(in_sand, 50, 2.0) * np.exp(np.random.normal(0, 0.2, depth.size))
phi = np.where(in_sand, 0.22, 0.08) + np.random.normal(0, 0.02, depth.size)
sw  = np.where(in_sand, 0.20, 0.80) + np.random.normal(0, 0.04, depth.size)
sw  = np.clip(sw, 0, 1)

# TODO: build a 4-track shared-y log display
# fig, axes = plt.subplots(1, 4, figsize=(12, 9), sharey=True)
# Track 1 - gr
# Track 2 - rt with log x-scale
# Track 3 - phi
# Track 4 - sw with fill_betweenx(depth, sw, 1.0, color="green", alpha=0.3)
# axes[0].invert_yaxis()
# plt.show()

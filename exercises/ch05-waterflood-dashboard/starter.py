import numpy as np
import matplotlib.pyplot as plt

t = np.arange(0, 36)

# TODO: synthesise rates / cumulatives / injection
# oil_rate     = ...
# water_rate   = ...
# water_cut    = ...
# cum_oil      = ...
# cum_water_inj = ...
# inj_a, inj_b, inj_c = ...

fig, axes = plt.subplots(2, 2, figsize=(14, 9))

# Panel 1: oil + water rate, dual y-axis (use axes[0, 0].twinx())
# Panel 2: water cut + axhline at 0.90
# Panel 3: cum_oil vs cum_water_inj
# Panel 4: three injection-well lines

fig.suptitle("Waterflood Surveillance Dashboard", fontweight="bold")
plt.tight_layout()
plt.show()

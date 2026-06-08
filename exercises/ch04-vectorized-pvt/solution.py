import numpy as np

pressures = np.array([1500, 2000, 2500, 3000, 3500])
P_b = 2500

bo = np.where(pressures <= P_b, 1.0 + 0.00012 * (P_b - pressures), 1.0)
print(bo)

import numpy as np

# Depth grid
depths_arr = np.asarray(depths, dtype=float)
expect(len(depths_arr), 13, name="depths length")
expect(float(depths_arr[0]), 0.0,     tol={"abs": 1e-9}, name="depths[0] = 0 ft")
expect(float(depths_arr[-1]), 12000.0, tol={"abs": 1e-9}, name="depths[-1] = 12000 ft")

# Pressure at total depth - 0.052 × MW × 12000
expect(float(np.asarray(pressure_8_5)[-1]),  5304.0, tol={"abs": 1e-6},
       name="P_8.5 @ 12000 ft",
       hint="P = 0.052 × MW × TVD; with MW=8.5 and TVD=12000 you should land at 5304 psi.")
expect(float(np.asarray(pressure_10_5)[-1]), 6552.0, tol={"abs": 1e-6}, name="P_10.5 @ 12000 ft")
expect(float(np.asarray(pressure_14_0)[-1]), 8736.0, tol={"abs": 1e-6}, name="P_14.0 @ 12000 ft")

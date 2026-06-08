import numpy as np

# Depth grid: 0 to 15000 ft in 500-ft steps → 31 points.
depths_arr = np.asarray(depths, dtype=float)
expect(len(depths_arr), 31, name="depths length",
       hint="0, 500, 1000, ..., 15000 - that's 31 evenly spaced points.")
expect(float(depths_arr[0]),  0.0,     tol={"abs": 1e-9}, name="depths[0] = 0 ft")
expect(float(depths_arr[-1]), 15000.0, tol={"abs": 1e-9}, name="depths[-1] = 15000 ft")

# Temperature at depth: 80 + 0.014 × depth.
temps_f_arr = np.asarray(temps_f, dtype=float)
expect(float(temps_f_arr[0]),  80.0,  tol={"abs": 1e-6}, name="surface temperature")
expect(float(temps_f_arr[-1]), 80.0 + 0.014 * 15000, tol={"abs": 1e-6},
       name="BHT at 15,000 ft")

# Depth at which temperature reaches 300 °F: (300 - 80) / 0.014
expect(float(depth_300f), (300 - 80) / 0.014, tol={"abs": 1e-6},
       name="depth_300f",
       hint="Solve 300 = 80 + 0.014·D for D analytically, no search needed.")

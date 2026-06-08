expect(p_kpa,    4800 * 6.89476,   tol={"abs": 1e-6}, name="p_kpa")
expect(depth_m,  9200 * 0.3048,    tol={"abs": 1e-9}, name="depth_m")
expect(vol_m3,   15000 * 0.158987, tol={"abs": 1e-6}, name="vol_m3")
expect(rho_kgm3, 11.6 * 119.826,   tol={"abs": 1e-6}, name="rho_kgm3")
expect(sg,       141.5 / (35 + 131.5), tol={"abs": 1e-9}, name="sg")

# Bonus: round-trip back to API gravity.
expect(api_back, 35.0, tol={"abs": 1e-6}, name="api_back (round-trip 35° API)")

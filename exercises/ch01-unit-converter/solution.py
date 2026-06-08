p_kpa    = 4800 * 6.89476
depth_m  = 9200 * 0.3048
vol_m3   = 15000 * 0.158987
rho_kgm3 = 11.6 * 119.826
sg       = 141.5 / (35 + 131.5)
api_back = 141.5 / sg - 131.5

print(f"4800 psi  = {p_kpa:.1f} kPa")
print(f"9200 ft   = {depth_m:.2f} m")
print(f"15000 bbl = {vol_m3:.2f} m^3")
print(f"11.6 ppg  = {rho_kgm3:.2f} kg/m^3")
print(f"35 API    = {sg:.4f} SG")
print(f"SG → API  = {api_back:.4f}  (should be 35)")

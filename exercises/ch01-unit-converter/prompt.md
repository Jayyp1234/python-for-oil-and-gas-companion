Convert these oilfield values to SI units and store each result in the
indicated variable:

1. **Pressure**: 4,800 psi → kPa  (1 psi = 6.89476 kPa) → `p_kpa`
2. **Depth**: 9,200 ft → m  (1 ft = 0.3048 m) → `depth_m`
3. **Volume**: 15,000 bbl → m³  (1 bbl = 0.158987 m³) → `vol_m3`
4. **Density**: 11.6 ppg → kg/m³  (1 ppg = 119.826 kg/m³) → `rho_kgm3`
5. **API gravity**: 35° API → specific gravity using
   $SG = 141.5 / (API + 131.5)$ → `sg`. Verify your result is approximately
   `0.8498`.

**Bonus.** Convert the specific gravity *back* to API using
$API = 141.5 / SG - 131.5$ and store it in `api_back`. Confirm you recover
the original 35° within rounding tolerance.

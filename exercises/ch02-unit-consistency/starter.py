def hydrostatic_psi(mud_weight, tvd, mw_unit, depth_unit):
    """
    TODO:
      1. validate mw_unit ∈ {"ppg", "kg/m3"} else raise ValueError
      2. validate depth_unit ∈ {"ft", "m"} else raise ValueError
      3. convert mud_weight to ppg if it came in kg/m3
      4. convert tvd to ft if it came in m
      5. return 0.052 * mw_ppg * tvd_ft
    """
    pass


print(hydrostatic_psi(10.0, 10000, "ppg", "ft"))         # ≈ 5200 psi
print(hydrostatic_psi(1198.26, 3048, "kg/m3", "m"))      # same well, SI inputs

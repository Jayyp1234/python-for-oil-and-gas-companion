def hydrostatic_psi(mud_weight, tvd, mw_unit, depth_unit):
    if mw_unit == "ppg":
        mw_ppg = mud_weight
    elif mw_unit == "kg/m3":
        mw_ppg = mud_weight / 119.826
    else:
        raise ValueError(f"unknown mw_unit {mw_unit!r}; use 'ppg' or 'kg/m3'")

    if depth_unit == "ft":
        tvd_ft = tvd
    elif depth_unit == "m":
        tvd_ft = tvd / 0.3048
    else:
        raise ValueError(f"unknown depth_unit {depth_unit!r}; use 'ft' or 'm'")

    return 0.052 * mw_ppg * tvd_ft


a = hydrostatic_psi(10.0, 10000, "ppg", "ft")
b = hydrostatic_psi(1198.26, 3048, "kg/m3", "m")
print(f"oilfield: {a:.2f} psi")
print(f"SI:       {b:.2f} psi")
print(f"|Δ|     : {abs(a - b):.4f} psi  (should be < 1)")

tvd_ft = 8000
p_formation = 3500
p_fracture = 5200

mw_min = p_formation / (0.052 * tvd_ft)
mw_max = p_fracture  / (0.052 * tvd_ft)

step = (mw_max - mw_min) / 4
mw_schedule = [mw_min + i * step for i in range(5)]

print(f"Window: {mw_min:.2f} – {mw_max:.2f} ppg")
for mw in mw_schedule:
    print(f"  MW={mw:.2f} → P={0.052 * mw * tvd_ft:.0f} psi")

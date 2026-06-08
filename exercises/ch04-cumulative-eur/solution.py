import numpy as np

t_days = np.array([0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330, 360])
q_bopd = np.array([1000, 860, 740, 640, 560, 490, 430, 380, 335, 295, 260, 230, 200])

cum_stb = float(np.trapz(q_bopd, t_days))

slope, intercept = np.polyfit(t_days, np.log(q_bopd), 1)
Di_per_day = -float(slope)
qi = float(np.exp(intercept))

q_econ = 30
eur_stb = (qi - q_econ) / Di_per_day

print(f"Cumulative (360 d):  {cum_stb:>10,.0f} STB")
print(f"Di:                  {Di_per_day:.5f} /day")
print(f"qi (fit):            {qi:.1f} bopd")
print(f"EUR (q_econ=30):     {eur_stb:>10,.0f} STB")

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

np.random.seed(17)
months = np.arange(0, 36)

wells = [
    ("OD-001", 1500, 0.04, 7.005, 4.770, 0.42),
    ("OD-002",  500, 0.06, 7.012, 4.775, 0.88),
    ("OD-003", 1200, 0.05, 7.008, 4.768, 0.56),
    ("OD-004",  900, 0.05, 7.018, 4.778, 0.71),
    ("OD-005", 2200, 0.03, 7.001, 4.772, 0.22),
    ("OD-007", 2900, 0.04, 6.998, 4.766, 0.08),
    ("OD-009", 1700, 0.04, 7.010, 4.770, 0.34),
    ("OD-010",  900, 0.06, 7.020, 4.782, 0.78),
]

rows_hist = []
rows_snap = []
for name, qi, di, lon, lat, wc in wells:
    rate36 = qi * np.exp(-di * months)
    for m, r in zip(months, rate36):
        rows_hist.append({"well": name, "month": int(m), "oil_bopd": float(r)})
    rows_snap.append({
        "well": name, "lon": lon, "lat": lat,
        "oil_bopd": float(rate36[-1]), "water_cut": wc,
    })

hist     = pd.DataFrame(rows_hist)
snapshot = pd.DataFrame(rows_snap)

# TODO: build a 2x2 field-report figure
# fig, axes = plt.subplots(2, 2, figsize=(14, 9))
# axes[0,0] - field total oil over time   (use hist.groupby('month')['oil_bopd'].sum())
# axes[0,1] - top 5 by current rate (barh, invert y)
# axes[1,0] - histogram of snapshot['water_cut']
# axes[1,1] - bubble map (scatter with size + color, plus colorbar)
# fig.suptitle('...')
# plt.tight_layout(); plt.show()

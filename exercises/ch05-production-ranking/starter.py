import pandas as pd
import matplotlib.pyplot as plt

wells = pd.DataFrame({
    "well":      ["OD-001","OD-002","OD-003","OD-004","OD-005","OD-006",
                  "OD-007","OD-008","OD-009","OD-010","OD-011","OD-012"],
    "oil_bopd":  [1842,    320,    1155,   620,   2210,   85,
                  2950,    410,   1520,   780,   1090,   240],
    "water_cut": [0.42,   0.88,   0.56,  0.71,  0.22,  0.92,
                  0.08,   0.65,  0.34,  0.78,  0.45,   0.83],
})

# 1. TODO: top10 sorted descending by oil_bopd
top10 = None

# 2. TODO: barh chart, colors by water cut, y-axis inverted, value labels
# fig, ax = plt.subplots(figsize=(8, 6))
# ax.barh(top10["well"], top10["oil_bopd"], color=...)
# ax.invert_yaxis()
# for bar, rate in zip(...): ax.text(...)
# plt.show()

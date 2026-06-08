import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

np.random.seed(11)
months = np.arange(0, 36)
wells_meta = [
    ("OD-001", 1500, 0.04),
    ("OD-003", 1200, 0.05),
    ("OD-005", 2000, 0.03),
    ("OD-007", 1800, 0.06),
    ("OD-008",  900, 0.07),
]
rows = []
for name, qi, di in wells_meta:
    for m in months:
        rows.append({"well": name, "month": int(m), "oil_bopd": float(qi * np.exp(-di * m))})
df = pd.DataFrame(rows)

fig, ax = plt.subplots(figsize=(10, 5))
for well, group in df.groupby("well"):
    ax.plot(group["month"], group["oil_bopd"], linewidth=1.6, label=well)

ax.set_xlabel("Month")
ax.set_ylabel("Oil rate (bopd)")
ax.set_title("Field oil-rate history by well")
ax.legend(title="Well", loc="upper right")
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

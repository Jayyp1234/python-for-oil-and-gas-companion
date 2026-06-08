import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

np.random.seed(7)
n = 40
well_data = pd.DataFrame({
    "porosity":   np.clip(np.random.normal(0.18, 0.05, n), 0.05, 0.30),
    "ip_rate":    np.clip(np.random.normal(1500, 400, n), 200, 4000),
    "water_cut":  np.clip(np.random.beta(2, 5, n), 0, 1),
})
# Assign each well to a region by random coordinate
well_data["Region"] = np.where(np.random.rand(n) < 0.5, "North", "South")

# TODO: build a 1×3 Seaborn comparison
# fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
# Panel 1 - sns.boxplot(data=..., x="Region", y="water_cut", ax=axes[0])
# Panel 2 - sns.scatterplot(data=..., x="porosity", y="ip_rate", hue="Region", ax=axes[1])
# Panel 3 - sns.barplot(data=..., x="Region", y="ip_rate", ax=axes[2])
# fig.suptitle("...")
# plt.tight_layout(); plt.show()

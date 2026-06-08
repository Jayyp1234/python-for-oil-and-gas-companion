import pandas as pd

# Two years of monthly oil. OD-001 declines smoothly except one spike;
# OD-002 declines smoothly with no anomaly.
rows = []
for i in range(24):
    rows.append({"well_id": "OD-001", "month": i + 1, "oil_bopd": 2400 - 15 * i})
    rows.append({"well_id": "OD-002", "month": i + 1, "oil_bopd": 1800 - 12 * i})
df = pd.DataFrame(rows)

# Plant a spike in OD-001, month 11 (e.g. a well test or a data error).
df.loc[(df["well_id"] == "OD-001") & (df["month"] == 11), "oil_bopd"] = 5500


def flag_outliers(df, well_col, value_col, n_sigma=3.0):
    """Rows where |z-score| > n_sigma, with a z_score column added."""
    # TODO
    pass


print(flag_outliers(df, "well_id", "oil_bopd"))

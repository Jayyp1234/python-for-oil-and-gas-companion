import pandas as pd

rows = []
for i in range(24):
    rows.append({"well_id": "OD-001", "month": i + 1, "oil_bopd": 2400 - 15 * i})
    rows.append({"well_id": "OD-002", "month": i + 1, "oil_bopd": 1800 - 12 * i})
df = pd.DataFrame(rows)
df.loc[(df["well_id"] == "OD-001") & (df["month"] == 11), "oil_bopd"] = 5500


def flag_outliers(df, well_col, value_col, n_sigma=3.0):
    flagged = []
    for well, g in df.groupby(well_col):
        mean = g[value_col].mean()
        std = g[value_col].std()  # sample std (ddof=1)
        if not std or pd.isna(std):
            continue
        z = (g[value_col] - mean) / std
        hit = g[z.abs() > n_sigma].copy()
        hit["z_score"] = z[z.abs() > n_sigma]
        flagged.append(hit)
    if flagged:
        return pd.concat(flagged).reset_index(drop=True)
    return pd.DataFrame(columns=list(df.columns) + ["z_score"])


out = flag_outliers(df, "well_id", "oil_bopd")
for _, r in out.iterrows():
    print(f"{r['well_id']} month {int(r['month'])}: {r['oil_bopd']} bopd "
          f"(z = {r['z_score']:+.2f}) -- review")

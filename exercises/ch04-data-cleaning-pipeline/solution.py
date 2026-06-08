import pandas as pd
import numpy as np

raw = pd.DataFrame({
    "well":      ["OD-001", "OD-001", "OD-001",
                  "OD-002", "OD-002", "OD-002",
                  "OD-003", "OD-003", "OD-003",
                  "OD-005", "OD-005", "OD-005"],
    "date":      pd.to_datetime([
        "2026-01-01", "2026-02-01", "2026-03-01",
        "2026-01-01", "2026-02-01", "2026-03-01",
        "2026-01-01", "2026-02-01", "2026-03-01",
        "2026-01-01", "2026-02-01", "2026-03-01",
    ]),
    "oil_bopd":   [1842, 1790, 1735,
                   965,  np.nan, 940,
                   12500, 1200, -50,
                   2210, np.nan, 2085],
    "water_bwpd": [1100, 1180, 1250,
                   2000, 2050, 2100,
                   1700, 1850, 1950,
                    800,  860,  920],
})


def clean_production(raw):
    out = raw.copy()

    # Step 1 - physically impossible oil rates → NaN
    out.loc[out["oil_bopd"] < 0, "oil_bopd"] = np.nan
    out.loc[out["oil_bopd"] > 8000, "oil_bopd"] = np.nan

    # Step 2 - sort by (well, date) so interpolation is in time order
    out = out.sort_values(["well", "date"]).reset_index(drop=True)

    # Step 3 - linear interpolate oil_bopd within each well
    out["oil_bopd"] = out.groupby("well")["oil_bopd"].transform(
        lambda s: s.interpolate(method="linear", limit=2)
    )

    # Step 4 - derived columns
    out["total_liquid_bpd"] = out["oil_bopd"] + out["water_bwpd"]
    out["water_cut_pct"] = (out["water_bwpd"] / out["total_liquid_bpd"] * 100).round(1)

    return out


clean = clean_production(raw)
print(clean.to_string(index=False))

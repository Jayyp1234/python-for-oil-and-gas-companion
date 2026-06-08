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
    # OD-001: clean
    # OD-002: month 2 missing (NaN sensor dropout)
    # OD-003: month 1 has impossible 12,500; month 3 has -50 sensor error
    # OD-005: month 2 missing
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
    """Clean the production DataFrame and return a new (non-mutating) copy."""
    # TODO: 1) impossible→NaN, 2) sort, 3) interpolate per well, 4) derived columns
    pass


clean = clean_production(raw)
print(clean.head(10).to_string(index=False))

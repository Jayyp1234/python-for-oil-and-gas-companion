import numpy as np
import pandas as pd

records = [
    {"well_id": "OD-001", "date": "2023-01-01", "oil_bopd": 2400, "water_bwpd": 120,  "gas_mscfd": 1900, "days_on": 31},
    {"well_id": "OD-001", "date": "2023-02-01", "oil_bopd": 2350, "water_bwpd": 140,  "gas_mscfd": 1880, "days_on": 28},
    {"well_id": "OD-001", "date": "2023-02-01", "oil_bopd": 2350, "water_bwpd": 140,  "gas_mscfd": 1880, "days_on": 28},  # duplicate export
    {"well_id": "OD-001", "date": "2023-03-01", "oil_bopd": -50,  "water_bwpd": 160,  "gas_mscfd": 1850, "days_on": 31},  # data-entry error
    {"well_id": "OD-001", "date": "2023-04-01", "oil_bopd": 2280, "water_bwpd": None, "gas_mscfd": 1820, "days_on": 30},  # meter failure
    {"well_id": "OD-002", "date": "2023-01-01", "oil_bopd": 1800, "water_bwpd": 300,  "gas_mscfd": 1500, "days_on": 31},
    {"well_id": "OD-002", "date": "2023-02-01", "oil_bopd": 1750, "water_bwpd": 330,  "gas_mscfd": 1480, "days_on": 28},
    {"well_id": "OD-002", "date": "2023-03-01", "oil_bopd": 1700, "water_bwpd": 360,  "gas_mscfd": 1460, "days_on": 31},
]


def load_and_clean_production(records):
    """Return (cleaned_df, summary_dict)."""
    # TODO
    pass


df, summary = load_and_clean_production(records)
print(summary)
print(df.to_string(index=False))

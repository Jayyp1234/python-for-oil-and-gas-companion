import pandas as pd

# OD-001 reports every month; OD-002 misses Mar+Apr (a 2-month shut-in);
# OD-003 misses Mar (a single workover month).
prod = pd.DataFrame([
    {"well_id": "OD-001", "date": "2023-01-01", "oil_bopd": 2400},
    {"well_id": "OD-001", "date": "2023-02-01", "oil_bopd": 2350},
    {"well_id": "OD-001", "date": "2023-03-01", "oil_bopd": 2300},
    {"well_id": "OD-001", "date": "2023-04-01", "oil_bopd": 2260},
    {"well_id": "OD-001", "date": "2023-05-01", "oil_bopd": 2220},
    {"well_id": "OD-001", "date": "2023-06-01", "oil_bopd": 2180},
    {"well_id": "OD-002", "date": "2023-01-01", "oil_bopd": 1800},
    {"well_id": "OD-002", "date": "2023-02-01", "oil_bopd": 1760},
    {"well_id": "OD-002", "date": "2023-05-01", "oil_bopd": 1680},
    {"well_id": "OD-002", "date": "2023-06-01", "oil_bopd": 1650},
    {"well_id": "OD-003", "date": "2023-01-01", "oil_bopd": 3100},
    {"well_id": "OD-003", "date": "2023-02-01", "oil_bopd": 3050},
    {"well_id": "OD-003", "date": "2023-04-01", "oil_bopd": 2980},
])
prod["date"] = pd.to_datetime(prod["date"])


def find_production_gaps(df, well_col, date_col):
    """DataFrame: <well_col>, gap_start, gap_end, gap_months (one row per gap)."""
    # TODO
    pass


print(find_production_gaps(prod, "well_id", "date"))

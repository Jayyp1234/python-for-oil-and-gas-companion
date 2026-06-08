import pandas as pd

headers = pd.DataFrame([
    {"well": "OD-001", "field": "OML 58", "lat": 4.77, "lon": 7.01, "operator": "NATIONAL PETRO"},
    {"well": "OD-002", "field": "OML 58", "lat": 4.78, "lon": 7.02, "operator": "NATIONAL PETRO"},
    {"well": "OD-003", "field": "OML 58", "lat": 4.76, "lon": 7.00, "operator": "NATIONAL PETRO"},
])

prod = pd.DataFrame([
    {"well": "OD-001", "date": "2023-01-01", "oil_bopd": 2400, "days_on": 31},
    {"well": "OD-001", "date": "2023-02-01", "oil_bopd": 2350, "days_on": 28},
    {"well": "OD-001", "date": "2023-03-01", "oil_bopd": 2300, "days_on": 31},
    {"well": "OD-002", "date": "2023-01-01", "oil_bopd": 1800, "days_on": 31},
    {"well": "OD-002", "date": "2023-02-01", "oil_bopd": 1750, "days_on": 28},
    {"well": "OD-002", "date": "2023-03-01", "oil_bopd": 1700, "days_on": 31},
    {"well": "OD-003", "date": "2023-01-01", "oil_bopd": 3100, "days_on": 31},
    {"well": "OD-003", "date": "2023-02-01", "oil_bopd": 3000, "days_on": 28},
    {"well": "OD-003", "date": "2023-03-01", "oil_bopd": 2950, "days_on": 31},
])
prod["date"] = pd.to_datetime(prod["date"])


def merge_well_data(headers, prod):
    """Left-join header columns onto each production row."""
    # TODO
    pass


def field_monthly_oil(prod):
    """Series: total field oil rate per month."""
    # TODO
    pass


def well_contribution(prod):
    """DataFrame: well, cum_oil_bbl, pct_of_field, sorted by volume desc."""
    # TODO
    pass


def top_producer(prod):
    """Name of the well with the most cumulative oil."""
    # TODO
    pass


print(well_contribution(prod))
print("Top producer:", top_producer(prod))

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
    return prod.merge(headers, on="well", how="left")


def field_monthly_oil(prod):
    return prod.groupby("date")["oil_bopd"].sum()


def well_contribution(prod):
    volume = prod["oil_bopd"] * prod["days_on"]
    cum = volume.groupby(prod["well"]).sum().rename("cum_oil_bbl").reset_index()
    cum["pct_of_field"] = 100.0 * cum["cum_oil_bbl"] / cum["cum_oil_bbl"].sum()
    return cum.sort_values("cum_oil_bbl", ascending=False).reset_index(drop=True)


def top_producer(prod):
    return well_contribution(prod).iloc[0]["well"]


contrib = well_contribution(prod)
print(contrib.to_string(index=False))
print(f"Top producer: {top_producer(prod)} "
      f"({contrib.iloc[0]['pct_of_field']:.1f}% of field)")

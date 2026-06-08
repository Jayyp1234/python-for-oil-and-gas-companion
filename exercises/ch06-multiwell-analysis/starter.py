import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# One year of monthly oil for three wells (exponential decline).
_specs = [("OD-001", 2400, 0.05), ("OD-002", 1800, 0.07), ("OD-003", 3100, 0.04)]
_dates = pd.date_range("2023-01-01", periods=12, freq="MS")
_rows = []
for _name, _qi, _di in _specs:
    for _i, _d in enumerate(_dates):
        _rows.append({"well_id": _name, "date": _d,
                      "oil_bopd": round(_qi * np.exp(-_di * _i)), "days_on": 30})
df = pd.DataFrame(_rows)


def well_date_ranges(df):
    """dict: well -> (first_date, last_date)."""
    # TODO
    pass


def field_monthly_oil(df):
    """Series: total field oil rate per month."""
    # TODO
    pass


def peak_month(df):
    """Date of the highest field rate."""
    # TODO
    pass


def field_cum_oil_bbl(df):
    """Total field oil volume = sum(oil_bopd * days_on)."""
    # TODO
    pass


def avg_decline_rate(df):
    """Secant exponential decline (per month) from peak to final month."""
    # TODO
    pass


# TODO: plot field monthly oil rate over time.

print("Peak:", peak_month(df), "| cum:", field_cum_oil_bbl(df))

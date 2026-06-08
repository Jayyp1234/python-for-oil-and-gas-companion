import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

survey = pd.DataFrame([
    {"well": "OD-001", "date": "2023-01-15", "sbhp_psi": 4850},
    {"well": "OD-001", "date": "2023-07-20", "sbhp_psi": 4620},
    {"well": "OD-001", "date": "2024-01-10", "sbhp_psi": 4390},
    {"well": "OD-001", "date": "2024-07-15", "sbhp_psi": 4185},
    {"well": "OD-003", "date": "2023-06-01", "sbhp_psi": 5100},
    {"well": "OD-003", "date": "2024-01-15", "sbhp_psi": 4750},
    {"well": "OD-003", "date": "2024-07-01", "sbhp_psi": 4520},
    {"well": "OD-005", "date": "2023-03-01", "sbhp_psi": 4200},
    {"well": "OD-005", "date": "2024-03-01", "sbhp_psi": 4050},
    {"well": "OD-005", "date": "2024-09-01", "sbhp_psi": 3920},
])
survey["date"] = pd.to_datetime(survey["date"])

DAYS_PER_MONTH = 30.4375
P_ABANDON = 2000


def decline_rate_psi_per_month(df, well):
    """Slope (psi/month) of SBHP vs. months since the first survey."""
    # TODO
    pass


def fastest_depleting(df):
    """The well with the most negative decline rate."""
    # TODO
    pass


def months_to_abandonment(df, well, p_abandon=P_ABANDON):
    """Months from the latest survey until SBHP reaches p_abandon."""
    # TODO
    pass


# TODO: plot SBHP vs. months for each well, with a fitted trend line.

print("Fastest depleting:", fastest_depleting(survey))

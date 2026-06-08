import pandas as pd
import matplotlib.pyplot as plt

metrics = pd.DataFrame([
    {"well": "OD-001", "oil_bopd": 1800, "water_cut": 0.25, "gor_slope_abs":  5, "fwhp_slope_abs":  8},
    {"well": "OD-002", "oil_bopd":  900, "water_cut": 0.55, "gor_slope_abs": 20, "fwhp_slope_abs": 16},
    {"well": "OD-005", "oil_bopd": 2400, "water_cut": 0.10, "gor_slope_abs":  3, "fwhp_slope_abs":  6},
    {"well": "OD-007", "oil_bopd": 1300, "water_cut": 0.40, "gor_slope_abs": 12, "fwhp_slope_abs": 12},
    {"well": "OD-009", "oil_bopd": 1700, "water_cut": 0.30, "gor_slope_abs":  8, "fwhp_slope_abs": 10},
])

DEFAULT_WEIGHTS = {"oil_bopd": 0.40, "water_cut": 0.30, "gor_slope_abs": 0.15, "fwhp_slope_abs": 0.15}


def normalize_higher_better(series):
    """Scale a Series to 0-100 where the max scores 100."""
    # TODO
    pass


def normalize_lower_better(series):
    """Scale a Series to 0-100 where the min scores 100."""
    # TODO
    pass


def composite_score(df, weights=DEFAULT_WEIGHTS):
    """Weighted 0-100 score per well."""
    # TODO
    pass


def rank_wells(df, weights=DEFAULT_WEIGHTS):
    """df sorted by score descending, with a 1-based rank column."""
    # TODO
    pass


# TODO: draw a horizontal bar chart of the composite scores.

print(rank_wells(metrics))

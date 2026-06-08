import pandas as pd

# A log delivered in metric units.
df = pd.DataFrame({
    "DEPTH": [1000.0, 2000.0],   # metres
    "RHOB":  [2400.0, 2500.0],   # kg/m3
    "NPHI":  [18.0, 22.0],       # percent
    "TEMP":  [60.0, 80.0],       # degC
})
units = {"DEPTH": "m", "RHOB": "kg/m3", "NPHI": "pct", "TEMP": "degC"}

M_PER_FT = 0.3048


def standardize_log_units(df, units, target="oilfield"):
    """Return a copy of df with every column converted to the target system."""
    # TODO
    pass


print(standardize_log_units(df, units, "oilfield"))

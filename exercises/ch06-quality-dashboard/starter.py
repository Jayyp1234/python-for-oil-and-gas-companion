import numpy as np
import pandas as pd

# Build a realistic field export with every fault planted.
_d1 = pd.date_range("2023-01-01", periods=20, freq="MS")
_rows = []
for _i, _d in enumerate(_d1):
    _rows.append({"well_id": "OD-001", "date": _d, "oil_bopd": 2400 - 12 * _i, "water_bwpd": 120 + 5 * _i, "days_on": 30})
for _i, _d in enumerate(_d1):
    if _i == 15:        # OD-002 skips a month -> reporting gap
        continue
    _rows.append({"well_id": "OD-002", "date": _d, "oil_bopd": 1800 - 10 * _i, "water_bwpd": 300 + 8 * _i, "days_on": 30})
df = pd.DataFrame(_rows)

df.loc[(df["well_id"] == "OD-001") & (df["date"] == _d1[5]), "oil_bopd"] = -40        # impossible
df.loc[(df["well_id"] == "OD-001") & (df["date"] == _d1[12]), "water_bwpd"] = np.nan  # meter failure
df.loc[(df["well_id"] == "OD-002") & (df["date"] == _d1[10]), "oil_bopd"] = 7000      # spike outlier
_dup = df[(df["well_id"] == "OD-001") & (df["date"] == _d1[1])].copy()                # duplicate export
df = pd.concat([df, _dup], ignore_index=True)


def data_quality_report(df):
    """Return the data-quality report dict described in the prompt."""
    # TODO
    pass


import pprint
pprint.pprint(data_quality_report(df))

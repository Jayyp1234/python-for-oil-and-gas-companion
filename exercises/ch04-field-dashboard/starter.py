import pandas as pd
import matplotlib.pyplot as plt

# 24-month, five-well field history.
_specs = [
    # name,    oil0, oil_decl, water0, water_step, gas0
    ("OD-001", 2000, 0.015, 100, 12, 1000),
    ("OD-002", 1200, 0.020, 250, 25,  700),
    ("OD-005", 2600, 0.012,  90, 10, 1600),
    ("OD-007", 1500, 0.025, 180, 20,  850),
    ("OD-009", 1800, 0.018, 130, 15,  950),
]
_rows = []
for _name, _oil0, _doil, _w0, _dw, _gas0 in _specs:
    for i in range(24):
        _rows.append({
            "well": _name,
            "month": i + 1,
            "oil_bopd": round(_oil0 * (1 - _doil) ** i),
            "water_bwpd": _w0 + _dw * i,
            "gas_mscfd": round(_gas0 * (1 - 0.008) ** i),
        })
df = pd.DataFrame(_rows)


def latest_summary(df):
    """One row per well for the latest month (with water_cut, gor, mom_oil_change)."""
    # TODO
    pass


def field_total(summary):
    """Dict: field-wide oil_bopd, water_bwpd, gas_mscfd (ints)."""
    # TODO
    pass


# TODO: build a 2x3 figure (stacked oil contribution, field water-cut trend,
# oil-vs-water-cut scatter, plus more) with a suptitle.

print(latest_summary(df))
print(field_total(latest_summary(df)))

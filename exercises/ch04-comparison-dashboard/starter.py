import pandas as pd
import matplotlib.pyplot as plt

# Long-format field data: one row per well per month.
_specs = [
    # name,    oil0, oil_decl, water0, water_step, gas0, fwhp0, fwhp_decl
    ("OD-001", 1800, 0.020, 120, 20,  900, 2200, 10),
    ("OD-002",  900, 0.040, 300, 90,  600, 2050, 14),
    ("OD-005", 2400, 0.015,  80, 15, 1500, 2400,  8),
    ("OD-007", 1300, 0.030, 200, 40,  750, 2150, 12),
]
_rows = []
for _name, _oil0, _doil, _w0, _dw, _gas0, _fwhp0, _dfwhp in _specs:
    for i in range(12):
        _rows.append({
            "well": _name,
            "month": i + 1,
            "oil_bopd": round(_oil0 * (1 - _doil) ** i),
            "water_bwpd": _w0 + _dw * i,
            "gas_mscfd": round(_gas0 * (1 - 0.01) ** i),
            "fwhp_psi": _fwhp0 - _dfwhp * i,
        })
df = pd.DataFrame(_rows)


def add_derived(df):
    """Return a copy of df with water_cut and gor columns added."""
    # TODO
    pass


# TODO: build a 2x2 figure (oil, water cut, GOR, FWHP) with one line per well.

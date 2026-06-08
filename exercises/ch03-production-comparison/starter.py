import matplotlib.pyplot as plt

months = list(range(1, 13))

# Synthetic 12-month history: oil declines, water rises, gas tracks oil.
_specs = [
    # name,    oil0, oil_decl, water0, water_step, gas0, gas_decl
    ("OD-001", 1800, 0.020, 120, 20,  900, 0.010),
    ("OD-002",  900, 0.040, 300, 90,  600, 0.030),
    ("OD-005", 2400, 0.015,  80, 15, 1500, 0.010),
    ("OD-007", 1300, 0.030, 200, 40,  750, 0.020),
]
production = {}
for _name, _oil0, _doil, _w0, _dw, _gas0, _dgas in _specs:
    production[_name] = {
        "oil_bopd":   [round(_oil0 * (1 - _doil) ** i) for i in range(12)],
        "water_bwpd": [_w0 + _dw * i for i in range(12)],
        "gas_mscfd":  [round(_gas0 * (1 - _dgas) ** i) for i in range(12)],
    }


def water_cut(oil_bopd, water_bwpd):
    """Water fraction of total liquid; 0.0 when there is no liquid."""
    # TODO
    pass


def gor(oil_bopd, gas_mscfd):
    """Gas-oil ratio in scf/bbl; 0.0 when there is no oil."""
    # TODO
    pass


def first_month_wc_above(well_data, threshold=0.5):
    """1-based month where water cut first reaches threshold, else None."""
    # TODO
    pass


# TODO: build a 2x2 figure with one line per well in each panel
# (oil rate, water rate, GOR, water cut). Label axes; add a legend.

import matplotlib.pyplot as plt

months = list(range(1, 13))

_specs = [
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
    total = oil_bopd + water_bwpd
    return water_bwpd / total if total > 0 else 0.0


def gor(oil_bopd, gas_mscfd):
    return gas_mscfd * 1000 / oil_bopd if oil_bopd > 0 else 0.0


def first_month_wc_above(well_data, threshold=0.5):
    for i, (o, w) in enumerate(zip(well_data["oil_bopd"], well_data["water_bwpd"])):
        if water_cut(o, w) >= threshold:
            return i + 1
    return None


fig, axes = plt.subplots(2, 2, figsize=(12, 8))
for name, d in production.items():
    wc = [water_cut(o, w) for o, w in zip(d["oil_bopd"], d["water_bwpd"])]
    g = [gor(o, gm) for o, gm in zip(d["oil_bopd"], d["gas_mscfd"])]
    axes[0, 0].plot(months, d["oil_bopd"], marker="o", label=name)
    axes[0, 1].plot(months, d["water_bwpd"], marker="o", label=name)
    axes[1, 0].plot(months, g, marker="o", label=name)
    axes[1, 1].plot(months, wc, marker="o", label=name)

axes[0, 0].set_title("Oil rate"); axes[0, 0].set_ylabel("bopd")
axes[0, 1].set_title("Water rate"); axes[0, 1].set_ylabel("bwpd")
axes[1, 0].set_title("GOR"); axes[1, 0].set_ylabel("scf/bbl")
axes[1, 1].set_title("Water cut"); axes[1, 1].set_ylabel("fraction")
for ax in axes.flat:
    ax.set_xlabel("Month")
    ax.grid(True, alpha=0.3)
axes[0, 0].legend()
fig.suptitle("OML 58 - four-well production comparison", fontweight="bold")
plt.tight_layout()
plt.show()

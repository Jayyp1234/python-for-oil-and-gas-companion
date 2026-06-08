import matplotlib.pyplot as plt

# Structure: four wells, twelve months of each series.
expect(len(production), 4, name="four wells in production")
for _name, _d in production.items():
    expect(len(_d["oil_bopd"]), 12, name=f"{_name} has 12 months of oil")
    expect(len(_d["water_bwpd"]), 12, name=f"{_name} has 12 months of water")

# Guards against divide-by-zero.
expect(water_cut(0, 0), 0.0, name="water_cut(0, 0) → 0.0 (no liquid)")
expect(gor(0, 500), 0.0, name="gor with zero oil → 0.0")
expect(water_cut(500, 500), 0.5, name="water_cut(500, 500) → 0.50")

# Crossover logic on explicit data: wc = .091, .182, .333, .545(≥.5) → month 4.
_w = {"oil_bopd": [1000, 900, 800, 500, 400], "water_bwpd": [100, 200, 400, 600, 900]}
expect(first_month_wc_above(_w), 4, name="explicit crossover lands on month 4")

# A well that never reaches the threshold returns None.
_dry = {"oil_bopd": [1000, 1000, 1000], "water_bwpd": [10, 20, 30]}
expect(first_month_wc_above(_dry), None, name="no crossover → None")

# Each of the four panels carries one line per well (4 wells → ≥4 lines).
_axes = plt.gcf().get_axes()
for i, _ax in enumerate(_axes[:4]):
    expect_true(len(_ax.lines) >= 4, name=f"panel {i} has a line per well")

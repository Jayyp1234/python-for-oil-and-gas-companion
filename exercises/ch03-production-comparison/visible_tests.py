import matplotlib.pyplot as plt

# Water cut: 100 bwpd of water against 900 bopd of oil → 10%.
expect(water_cut(900, 100), 0.1, name="water_cut(900, 100) → 0.10")

# GOR: 1000 mscfd = 1,000,000 scf/day over 1000 bopd → 1000 scf/bbl.
expect(gor(1000, 1000), 1000.0, name="gor(1000 bopd, 1000 mscfd) → 1000 scf/bbl")

# OD-002 waters out: its water cut first crosses 50% in month 6.
expect(first_month_wc_above(production["OD-002"]), 6,
       name="OD-002 crosses 50% water cut in month 6",
       hint="Walk the months; return the 1-based index where water_cut ≥ 0.5.")

# The 2x2 comparison figure exists with all four panels.
_axes = plt.gcf().get_axes()
expect_true(len(_axes) >= 4, name="2x2 figure has four panels",
            hint="fig, axes = plt.subplots(2, 2, ...)")

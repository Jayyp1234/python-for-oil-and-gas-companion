import matplotlib.pyplot as plt

# Every well reached Agbada.
expect_true(set(wells_with_formation(formation_tops, "Agbada")) ==
            {"OD-001", "OD-003", "OD-005", "OD-007"},
            name="all four wells penetrated Agbada")

# Mean Agbada top = (3800 + 3650 + 3900 + 3600) / 4.
expect(average_top_depth(formation_tops, "Agbada"), 3737.5,
       name="average Agbada top → 3737.5 ft")

# At 5000 ft in OD-001 you are in the Agbada (top 3800; Akata is at 8200).
expect(formation_at_depth(formation_tops, "OD-001", 5000), "Agbada",
       name="formation_at_depth(OD-001, 5000) → Agbada",
       hint="Pick the formation with the deepest top that is still ≤ the target depth.")

# Correlation chart with depth increasing downward.
_ax = plt.gcf().get_axes()[0]
_lo, _hi = _ax.get_ylim()
expect_true(_lo > _hi, name="depth axis is inverted (shallow at top)",
            hint="ax.invert_yaxis() - geologists plot increasing depth downward.")

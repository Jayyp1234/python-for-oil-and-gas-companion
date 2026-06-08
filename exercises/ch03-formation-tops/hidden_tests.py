import matplotlib.pyplot as plt

# OD-007 never reached E3000, so it's excluded.
expect_true(set(wells_with_formation(formation_tops, "E3000")) ==
            {"OD-001", "OD-003", "OD-005"},
            name="E3000 excludes OD-007 (omitted key)")

# Mean E3000 top = (9400 + 9150 + 9600) / 3.
expect(average_top_depth(formation_tops, "E3000"), 9383.333333, tol={"abs": 1e-4},
       name="average E3000 top skips the well without it")

# Boundary: exactly at the E3000 top you are in E3000.
expect(formation_at_depth(formation_tops, "OD-001", 9400), "E3000",
       name="at the top depth you're in that formation (inclusive)")

# Shallower than the first top → None.
expect(formation_at_depth(formation_tops, "OD-001", 100), None,
       name="above the first formation top → None")

# Below OD-007's deepest top (Akata 7950, no E3000) → still Akata.
expect(formation_at_depth(formation_tops, "OD-007", 9000), "Akata",
       name="below the deepest known top → that formation")

# Between Benin and Agbada in OD-003 → Benin.
expect(formation_at_depth(formation_tops, "OD-003", 1000), "Benin",
       name="formation_at_depth(OD-003, 1000) → Benin")

# Chart carries one line per formation (4 formations → ≥4 lines).
_ax = plt.gcf().get_axes()[0]
expect_true(len(_ax.lines) >= 4, name="one correlation line per formation")

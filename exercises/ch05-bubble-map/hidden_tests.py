import matplotlib.pyplot as plt

fig = plt.gcf()

# A colorbar adds an extra axes - find it.
all_axes = fig.get_axes()
expect_true(len(all_axes) >= 2,
            name="figure has a colorbar (extra axes)",
            hint="fig.colorbar(sc, ax=ax) creates the colorbar axes.")

# Annotations: well names should appear as text on the main axes.
ax = all_axes[0]
text_strings = {t.get_text() for t in ax.texts}
expect_true("OD-007" in text_strings or "OD-001" in text_strings,
            name="at least one well name annotated on the map",
            hint="Loop field.iterrows() and ax.annotate(well_name, (lon, lat), ...).")

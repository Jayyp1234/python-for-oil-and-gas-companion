import matplotlib.pyplot as plt

# Region column added correctly with the right values.
expect_true("Region" in well_data.columns,
            name="well_data has a Region column")
expect_true(set(well_data["Region"].unique()).issubset({"North", "South"}),
            name="Region values are North or South",
            hint="Use np.where(...) to assign each well to one of the two regions.")

# Three panels rendered.
fig = plt.gcf()
axes = fig.get_axes()
expect_true(len(axes) >= 3, name="figure has at least 3 panels")

# Each panel has a title set.
for i, ax in enumerate(axes[:3]):
    expect_true(len(ax.get_title()) > 0,
                name=f"panel {i} has a title")

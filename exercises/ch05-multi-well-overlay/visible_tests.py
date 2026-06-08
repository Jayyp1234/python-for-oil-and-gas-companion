import matplotlib.pyplot as plt

ax = plt.gca()
expect_true(len(ax.lines) >= 5,
            name="plot has 5 lines (one per well)",
            hint="Loop over df.groupby('well') and call ax.plot(...) inside.")
expect_true(len(ax.get_xlabel()) > 0, name="x-axis label set")
expect_true(len(ax.get_ylabel()) > 0, name="y-axis label set")
expect_true(len(ax.get_title()) > 0, name="title set")
expect_true(ax.get_legend() is not None,
            name="legend is present",
            hint="Pass label=well on each ax.plot() and call ax.legend().")

import matplotlib.pyplot as plt

# A figure with exactly two subplots side by side.
expect_true(len(plt.get_fignums()) >= 1, name="figure was created")
fig = plt.gcf()
all_axes = fig.get_axes()
expect_true(len(all_axes) >= 2, name="figure has at least 2 subplots")

# Each subplot has at least 3 lines (one per well)
for i, ax in enumerate(all_axes[:2]):
    expect_true(len(ax.lines) >= 3,
                name=f"subplot {i} has at least 3 lines",
                hint="One line per well: gentle, moderate, aggressive.")

# One of the two axes must use a log y-scale.
y_scales = [ax.get_yscale() for ax in all_axes[:2]]
expect_true("log" in y_scales,
            name="exactly one panel uses a log y-scale",
            hint="axes[1].set_yscale('log') turns the right panel into a semi-log plot.")
expect_true("linear" in y_scales,
            name="the other panel uses a linear y-scale")

# Both axes labeled
for i, ax in enumerate(all_axes[:2]):
    expect_true(len(ax.get_xlabel()) > 0, name=f"subplot {i} x-label set")
    expect_true(len(ax.get_ylabel()) > 0, name=f"subplot {i} y-label set")

import matplotlib.pyplot as plt

fig = plt.gcf()
axes = fig.get_axes()
expect_true(len(axes) >= 4, name="figure has at least 4 tracks (subplots)")

# Each of the first 4 tracks has at least one curve plotted
for i, ax in enumerate(axes[:4]):
    expect_true(len(ax.lines) >= 1,
                name=f"track {i} has a plotted curve",
                hint="Each track needs an ax.plot(curve, depth, ...) call.")

# Y-axis must be inverted (depth-down petroleum convention)
ymin, ymax = axes[0].get_ylim()
expect_true(ymin > ymax, name="y-axis is inverted (depth-down)",
            hint="Call axes[0].invert_yaxis() - sharey makes the others follow.")

import matplotlib.pyplot as plt
from matplotlib.patches import PathPatch
from matplotlib.collections import PathCollection

fig = plt.gcf()
axes = fig.get_axes()

# Panel 1 (boxplot) - Seaborn boxplots add Patch / Line2D artists.
# Detect by looking for at least one axes with PathPatch artists.
boxplot_axes = [
    ax for ax in axes
    if any(isinstance(p, PathPatch) for p in ax.patches)
]
expect_true(len(boxplot_axes) >= 1,
            name="some panel has a boxplot",
            hint="sns.boxplot(data=well_data, x='Region', y='water_cut', ax=axes[0])")

# Panel 2 (scatterplot with hue) - Seaborn scatterplots create
# PathCollection objects on the axes.
scatter_axes = [
    ax for ax in axes
    if any(isinstance(c, PathCollection) for c in ax.collections)
]
expect_true(len(scatter_axes) >= 1,
            name="some panel has a scatterplot",
            hint="sns.scatterplot(data=..., x='porosity', y='ip_rate', hue='Region', ax=axes[1])")

# Figure-level suptitle exists.
expect_true(fig._suptitle is not None and len(fig._suptitle.get_text()) > 0,
            name="figure has a suptitle",
            hint="fig.suptitle('Regional comparison - North vs South').")

# Both regions appear in the data (otherwise grouped plots are meaningless).
unique = set(well_data["Region"].unique())
expect(unique, {"North", "South"},
       name="both North and South appear in the dataset",
       hint="Use np.where(np.random.rand(n) < 0.5, 'North', 'South').")

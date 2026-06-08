import matplotlib.pyplot as plt

ax = plt.gca()
expect(ax.get_yscale(), "log",
       name="permeability axis is log-scaled",
       hint="ax.set_yscale('log').")

# Two scatter calls → two PathCollection artists
from matplotlib.collections import PathCollection
collections = [c for c in ax.collections if isinstance(c, PathCollection)]
expect_true(len(collections) >= 2,
            name="two scatter groups (one per zone)",
            hint="Call ax.scatter() twice - once per zone.")

expect_true(ax.get_legend() is not None,
            name="legend identifies the zones",
            hint="Pass label='Zone A …' / label='Zone B …' on each scatter call.")
expect_true(len(ax.get_xlabel()) > 0, name="x-axis label set")
expect_true(len(ax.get_ylabel()) > 0, name="y-axis label set")

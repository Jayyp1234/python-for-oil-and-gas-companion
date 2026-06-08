import matplotlib.pyplot as plt
from matplotlib.collections import PathCollection

fig = plt.gcf()
ax = plt.gca()

# A single scatter PathCollection on the main axes
collections = [c for c in ax.collections if isinstance(c, PathCollection)]
expect_true(len(collections) >= 1,
            name="bubble map has a scatter layer",
            hint="Use ax.scatter(field['lon'], field['lat'], ...).")

# Sizes vary (size encoding used)
sizes = collections[0].get_sizes()
expect_true(len(set(sizes)) >= 2 if hasattr(sizes, "__iter__") else False,
            name="bubble sizes vary across wells",
            hint="Pass s=field['oil_bopd']/5 (or similar) to vary bubble sizes.")

# Axis labels
expect_true(len(ax.get_xlabel()) > 0, name="x-axis label set")
expect_true(len(ax.get_ylabel()) > 0, name="y-axis label set")
expect_true(len(ax.get_title()) > 0, name="title set")

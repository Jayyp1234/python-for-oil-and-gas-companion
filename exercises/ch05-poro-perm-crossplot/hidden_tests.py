import matplotlib.pyplot as plt

ax = plt.gca()

# Legend must contain two entries with non-empty distinct labels.
labels = [t.get_text() for t in ax.get_legend().get_texts()]
expect_true(len(labels) >= 2 and len(set(labels)) >= 2,
            name="legend has two distinct entries (Zone A / Zone B)")

# At least one axis label mentions porosity and one mentions permeability,
# in either order.
combined = (ax.get_xlabel() + " " + ax.get_ylabel()).lower()
expect_true("poros" in combined,
            name="some axis label mentions porosity")
expect_true("perm" in combined,
            name="some axis label mentions permeability")

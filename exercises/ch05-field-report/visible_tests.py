import matplotlib.pyplot as plt

fig = plt.gcf()
axes = fig.get_axes()

# 4 main panels (colorbar adds a 5th) - at least 4 axes total.
expect_true(len(axes) >= 4,
            name="figure has at least 4 panels",
            hint="fig, axes = plt.subplots(2, 2, ...)")

# Figure-level title
expect_true(fig._suptitle is not None and len(fig._suptitle.get_text()) > 0,
            name="figure has a suptitle",
            hint="fig.suptitle('OML 58 - monthly field report')")

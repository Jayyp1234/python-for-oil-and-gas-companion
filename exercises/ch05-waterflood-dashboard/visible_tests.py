import matplotlib.pyplot as plt

# A figure was created with at least 4 axes (2x2 grid). twinx() adds an
# extra axes too, so total may be 5.
fig = plt.gcf()
all_axes = fig.get_axes()
expect_true(len(all_axes) >= 4,
            name="figure has at least 4 axes (2×2 grid)",
            hint="Use fig, axes = plt.subplots(2, 2, ...)")

# A figure-level suptitle is set
expect_true(fig._suptitle is not None and len(fig._suptitle.get_text()) > 0,
            name="figure has a suptitle",
            hint="Use fig.suptitle('...').")

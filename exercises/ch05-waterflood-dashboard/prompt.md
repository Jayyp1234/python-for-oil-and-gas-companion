Build a 2×2 surveillance dashboard for a waterflood project. Synthesise
the underlying data and plot all four panels in **a single figure** built
with `fig, axes = plt.subplots(2, 2, figsize=(14, 9))`.

Use **36 monthly time-points** for everything (`t = np.arange(0, 36)`).
Build the data however you like (exponential decline, sigmoid water cut,
etc.); the grader only checks plot structure, not the exact synthetic
values.

Panels (build them in this order):

1. **`axes[0, 0]`: oil + water rate, dual y-axis.** Plot oil rate on the
   primary y-axis, water rate on a secondary axis created with
   `axes[0, 0].twinx()`. The chart must have at least 2 lines.
2. **`axes[0, 1]`: water cut over time** with a horizontal reference
   line at the **0.90** economic limit (`axhline`).
3. **`axes[1, 0]`: cumulative oil vs cumulative water injected.** Use
   `np.cumsum` to build the two cumulative series; plot the second
   against the first.
4. **`axes[1, 1]`: injection rate over time for 3 injection wells.**
   Three lines on one axis.

Add a `fig.suptitle(...)` for the dashboard title. Each panel needs axis
labels and (where multiple lines are shown) a legend.

> **Think about it:** in panel 3, what does the slope of cum-oil vs
> cum-water-injected tell you about sweep efficiency? What happens to
> that slope as the flood matures?

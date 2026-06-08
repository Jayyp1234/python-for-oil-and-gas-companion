Generate exponential-decline production for **three wells** with the same
initial rate and different decline rates:

- **Gentle**: $D_i = 0.02 / \text{month}$
- **Moderate**: $D_i = 0.05 / \text{month}$
- **Aggressive**: $D_i = 0.10 / \text{month}$

All start at $q_i = 1{,}000$ bbl/day. Compute monthly rates over **36
months** using $q(t) = q_i \cdot e^{-D_i \cdot t}$.

Build:

1. `t`: NumPy array `0, 1, ..., 36`.
2. `q_gentle`, `q_moderate`, `q_aggressive`: three NumPy arrays of rates.
3. A figure with **two side-by-side subplots** built via
   `fig, axes = plt.subplots(1, 2, figsize=(14, 5))`. The left axis
   `axes[0]` plots all three wells on a **linear** y-scale. The right
   axis `axes[1]` plots the same three wells on a **semi-log** y-scale
   (`axes[1].set_yscale("log")`).
4. Both panels need axis labels, a title, and a legend.

> **Think about it:** why does the petroleum industry prefer the
> semi-log view for decline analysis? What information becomes visible
> on the log scale that the linear scale hides?

A **cumulative production curve** is more readable when annotated with the
milestones it crossed. Build one for a single well over 36 months, then
mark when the well first crossed **100,000 STB** and **250,000 STB**
cumulative production.

The starter generates a daily oil-rate series sampled monthly.

Required:

1. Compute `cum_stb = np.cumsum(rate * 30)` (approx. days/month).
2. Plot `cum_stb / 1000` (in **kSTB**) against month on the main axis.
3. Find `month_100k`, the **first** month at which `cum_stb >=
   100_000`.
4. Find `month_250k`, the **first** month at which `cum_stb >=
   250_000`.
5. Add a vertical reference line (`ax.axvline`) at each of those
   months, with a text label naming the milestone.
6. Axis labels, title, light grid.

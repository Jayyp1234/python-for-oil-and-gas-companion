A pressure survey records static bottomhole pressure (SBHP) at a handful of
dates over a well's life. The slope of pressure against time tells the
reservoir engineer how fast the reservoir is depleting, and, extrapolated,
when a well will reach abandonment pressure.

The starter builds `survey` (columns: `well`, `date`, `sbhp_psi`) for three
wells, with `date` already parsed to datetime. Use `DAYS_PER_MONTH =
30.4375` to turn date gaps into months. Write three functions:

1. `decline_rate_psi_per_month(df, well)`: fit a straight line to that
   well's SBHP vs. **months since its first survey**
   (`np.polyfit(months, sbhp, 1)`) and return the slope (negative = depleting).
2. `fastest_depleting(df)`: the well with the steepest (most negative)
   decline rate.
3. `months_to_abandonment(df, well, p_abandon=2000)`: from the latest
   survey, how many months until the line reaches `p_abandon`:
   `(p_abandon − latest_sbhp) / rate`.

Then plot SBHP vs. months for all three wells, each with its fitted trend
line. A few pressure points and a ruler is the cheapest depletion diagnostic
in the business.

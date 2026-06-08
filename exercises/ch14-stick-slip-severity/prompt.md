## Exercise 14.4: Stick-Slip Severity Index
Extend the stick-slip detection function to return a severity index (0 to 1) based on the ratio of torque standard deviation to mean torque. Plot severity vs. depth and correlate with ROP. By how much does severe stick-slip reduce drilling rate?

---

The chapter's `detect_stick_slip(...)` only gives you a **yes/no flag**. A driller
wants to know *how bad* the dysfunction is and *what it costs in penetration rate*.
You will turn the boolean detector into a continuous **severity index** and then
quantify the ROP loss it causes on an OML well section.

The verified `detect_stick_slip(torque, rpm, window=50, torque_cv_threshold=0.3)`
is embedded for you (read it; you are extending the same idea) and a self-contained
`well` DataFrame is built for you with `np.random.seed(99)`: 600 rows over
`Depth` 8000 → 9200 ft, baseline `Torque` ~6000 ft-lbs, `RPM` ~120, `ROP` ~40 ft/hr,
with a clear **injected stick-slip zone from 8400 to 8800 ft** where the torque
swings violently (`6000 + 4000*sin(...)`) and the ROP is depressed by 18 ft/hr.

Your tasks:

1. Write `stick_slip_severity(torque, window=30)` returning a `pandas.Series`
   the same length as `torque`. For each rolling window it is the **torque
   coefficient of variation**:
   `rolling_std / rolling_mean` (use pandas' default `ddof=1` std, and
   `.replace(0, np.nan)` on the mean to avoid divide-by-zero), then **clipped to
   `[0, 1]`** so it reads as a 0-to-1 severity index. Leading rows are `NaN`
   (the window has not filled yet). That is expected.

2. Write `rop_reduction(df, severity_threshold=0.2, window=30)` that splits the
   rows by severity and returns a dict:
   - `severe` = rows where `severity > severity_threshold`
   - `mild`   = rows where `severity <= severity_threshold`
   - `'rop_severe'` = mean `df["ROP"]` over the severe rows
   - `'rop_mild'`   = mean `df["ROP"]` over the mild rows
   - `'reduction_pct'` = `100 * (1 - rop_severe / rop_mild)`

3. Assign the output variables exactly:
   - `severity = stick_slip_severity(well["Torque"])`
   - `max_severity = float(severity.max())`
   - `reduction = rop_reduction(well)`
   - `reduction_pct = float(reduction["reduction_pct"])`

> **Think about it:** severity is a *ratio* (std ÷ mean), so it is dimensionless
> and scale-invariant: doubling every torque reading leaves it unchanged. That is
> exactly why a CV beats raw standard deviation for comparing wells with different
> baseline torque. By how much does the severe zone drop the ROP versus the calm
> rock around it?

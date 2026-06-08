## Exercise 13.7: Anomaly Detection Tuning
Using the surveillance framework from this chapter, experiment with different window sizes (7, 14, 30, 60 days) and different sigma thresholds (1.5, 2.0, 2.5, 3.0). For each combination, count the number of true positives, false positives, and missed anomalies. Which combination gives the best balance?

---

We'll tune the **exact** surveillance series from this chapter on an OML-58 well:
a 365-day oil-rate record built from a gentle Arps-style decline plus Gaussian
noise, with an injected fault: a sudden ~60% drop at **day 200**, a partial
recovery, then a new lower baseline. The fault is deterministic because the
series is seeded with `np.random.seed(42)`; the verified `build_series()` builder
and the `SERIES` it produces are embedded for you. **Do not modify them.**

The chapter flags a point as anomalous when the daily rate falls outside a
rolling-mean ± σ·rolling-std band. With a *short* window and a *loose* σ you
catch every wobble (lots of false alarms). With a *long* window and a *tight* σ
you miss the fault entirely. Your job is to build the tunable detector and read
out the trade-off.

Constants embedded for you: `DAYS = 365`, `TRUE_ANOMALY_START = 200` (the index
where the injected drop begins), `WINDOWS = [7, 14, 30, 60]`,
`SIGMAS = [1.5, 2.0, 2.5, 3.0]`.

Your tasks:

1. Write `count_flags(series, window, sigma)`:
   - Wrap `series` in a `pandas.Series`.
   - Compute the rolling mean and rolling std with `.rolling(window)`.
   - A point is flagged when
     `rate < mean - sigma*std` **or** `rate > mean + sigma*std`.
   - The warm-up region (where the rolling window has fewer than `window`
     points) is `NaN` and must **not** be flagged.
   - Return the flag count as a plain `int`.

2. Write `tp_fp(series, window, sigma, true_start)`:
   - Flag points exactly as in `count_flags`.
   - A **true positive** is a flag at index `>= true_start` (inside the injected
     fault region); a **false positive** is a flag at index `< true_start`.
   - Return the tuple `(true_positives, false_positives)` as two ints.

3. Compute and expose these module-scope variables:
   ```python
   flags_14_2 = count_flags(SERIES, 14, 2.0)
   flags_7_2  = count_flags(SERIES, 7, 2.0)
   tp_14_2, fp_14_2 = tp_fp(SERIES, 14, 2.0, TRUE_ANOMALY_START)
   ```

> **Think about it:** the 14-day / 2σ chapter setting flags **15** points; of
> those, 7 land inside the real fault (true positives) and 8 are noise upstream
> (false positives). Tightening σ to 3.0 on the same window collapses that to a
> couple of flags. Why does widening σ always *reduce* the flag count for a fixed
> window? And what does that cost you in missed faults?

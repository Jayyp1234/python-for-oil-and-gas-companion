## Exercise 14.1: Drilling Data Cleanup
Load a drilling dataset and filter it to active drilling intervals only (ROP > 0, WOB > 5 klbf, RPM > 30). What percentage of the raw data represents actual drilling vs. tripping, circulating, and other activities?

---

A raw drilling log is never 100% drilling. While the bit is on bottom cutting
rock the channels look healthy, but the same file also holds **tripping** rows
(pulling pipe, `ROP = 0`), **circulating** rows (mud moving but no rock cut,
`WOB <= 5 klbf`), and **connection** rows (adding a stand, `RPM <= 30`). Before
you compute a single efficiency metric you must strip those out, exactly as the
book says: a row is *active drilling* only when

```
ROP > 0   AND   WOB > 5 klbf   AND   RPM > 30
```

A verified 240-row OML-127 raw log `raw_log` is embedded for you (**do not edit
it.** It has columns `'Depth (ft)'`, `'ROP (ft/hr)'`, `'WOB (klbf)'`, `'RPM'`,
built deterministically with `np.random.seed(140)` from one active block plus
known tripping / circulating / connection rows.

Your tasks:

1. Write `filter_active_drilling(df, rop_min=0.0, wob_min=5.0, rpm_min=30.0)`
   that returns a new DataFrame containing **only** the rows where
   `ROP (ft/hr) > rop_min` **AND** `WOB (klbf) > wob_min` **AND** `RPM > rpm_min`.
   Use **strict** `>` on all three. A row sitting exactly *at* a threshold is
   NOT active drilling.

2. Write `active_fraction(df, **kw)` that returns the active percentage as a
   `float` in `[0, 100]`: `100 * len(filter_active_drilling(df, **kw)) / len(df)`.
   It must forward `**kw` to `filter_active_drilling` so custom thresholds work.

3. Build the output variables the tests read:
   - `active_df` = `filter_active_drilling(raw_log)` (the cleaned DataFrame)
   - `n_active` = `int(len(active_df))`
   - `n_total`  = `int(len(raw_log))`
   - `active_pct` = `active_fraction(raw_log)` (a float)

> **Think about it:** the default `rop_min=0.0` plus the book's `wob_min=5.0`,
> `rpm_min=30.0` is the standard active-drilling filter. Why does using strict
> `>` instead of `>=` matter for a circulating row logged with exactly
> `WOB = 5.0`? And once you have `active_pct`, what does the *gap* below 100%
> tell the drilling engineer about rig time spent off bottom?

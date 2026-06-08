## Exercise 19.1: Tune the QC Net
In Project 1, the isolation-forest `contamination` controls how aggressively the pipeline quarantines log samples. Sweep it from 0.02 to 0.15, and for each value report how many of the four injected faults are caught and how many *good* samples are wrongly quarantined. Find the lowest setting that catches every injected fault, and state its false-alarm cost. Why is "catch everything" not automatically the right operating point on a 3,000-ft logging run?

---

Project 1's QC step quarantines bad log samples with an **isolation forest**. Its
`contamination` setting is the single knob that decides how aggressive the net
is: raise it and you flag more samples, lower it and you flag fewer. The
engineering question is not "can we catch everything?"; it is "what does
catching everything *cost* in false alarms on a 3,000-ft logging run?"

A broken copy of well **OD-007** is built for you with **four known magnitude
faults** injected (a density washout and three single-sample spikes), so you know
the ground truth. The `make_well` generator and the `broken_well` /
`FAULTS` helpers are embedded under a **do-not-edit** banner: use them exactly.

Write **one function**:

```python
def qc_sweep(contaminations=(0.02, 0.04, 0.06, 0.10, 0.15), seed=42):
    '''Sweep isolation-forest contamination and, for each value, report how many
    of the four injected faults are caught and how many GOOD samples are
    wrongly quarantined. Returns (sweep, lowest_c).'''
```

**Exact procedure:**

1. `new = broken_well(seed=seed)`; build the feature matrix exactly as the chapter
   does: `Xq = StandardScaler().fit_transform(np.column_stack([new.GR, new.RHOB, new.NPHI, np.log10(new.RT)]))`.
2. The bad rows are `bad_rows = set(sum(FAULTS.values(), []))` (a fault is *caught*
   if **any** of its rows is flagged).
3. For each `c` in `contaminations`, fit `IsolationForest(contamination=c, random_state=0)`
   on `Xq`, flag the samples it scores `-1`, then record a dict with int values:
   - `faults_caught`: how many of the four faults have at least one flagged row,
   - `false_alarms`: flagged rows that are **not** in `bad_rows`,
   - `n_flag`: total flagged rows.
4. Build `sweep` = `{round(float(c), 3): {...}}` keyed by contamination.
5. `lowest_c` = the **smallest** contamination whose `faults_caught == 4`
   (a plain Python float), or `None` if no swept value catches all four.
6. `return sweep, lowest_c`.

Then call it once at module level into the exact names the tests read:

```python
sweep, lowest_c = qc_sweep()
```

> **Think about it:** all four faults are already caught at the lowest
> contamination, yet pushing the knob to 0.15 quarantines *dozens* of perfectly
> good samples for no extra catch. On a real 3,000-ft run, every false alarm is a
> sample a petrophysicist has to inspect by hand. Why is the right operating point
> the *lowest* setting that clears the faults, not the highest you can afford?

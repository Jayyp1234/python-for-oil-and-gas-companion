## Exercise 19.6: What Is the Appraisal Well Worth?
In Project 4, halve the area uncertainty (tighten the triangular distribution, as a successful appraisal well would) and recompute the STOIIP P10/P50/P90. By how much does the P10-P90 range shrink? If an appraisal well costs \$8 MM and the development decision hinges on whether P90 STOIIP clears a 30-MMSTB threshold, is the well worth drilling? Make the value-of-information argument with numbers.

---

Project 4 ended on a recommendation, not a number: the STOIIP P10-P90 range is
driven by the *area*, so drill one appraisal well to tighten it before committing
the development. This exercise puts a value on that well: the essence of a
value-of-information decision.

The volumetric model `stoiip_of`, the input distributions, and the two area cases
(`AREA_BASE` wide, `AREA_TIGHT` halved around the mode: what a successful
appraisal well buys you) are in the **do-not-edit** block. Write **two functions**:

```python
def sample_stoiip(area_args, seed, K=10000):
    '''Monte-Carlo STOIIP. Draw order fixed: area, net, phi, sw, bo.'''

def appraisal_voi(seed=7, K=10000):
    '''Compare the STOIIP range before vs after the appraisal tightens area.'''
```

**Exact procedure:**

1. In `sample_stoiip`, seed `np.random.default_rng(seed)` and draw in this exact
   order: `area = rng.triangular(*area_args, K)`, `net = rng.normal(34, 3.5, K)`,
   `phi = rng.normal(0.24, 0.025, K)`, `sw = rng.normal(0.30, 0.05, K)`,
   `bo = rng.normal(1.25, 0.05, K)`, then return `stoiip_of(area, net, phi, sw, bo)`.
   (Fixing the order means only the *area* knowledge changes between the two cases.)
2. In `appraisal_voi`, take `np.percentile(..., [10, 50, 90])` (so index 0 is P90,
   the low side) for `AREA_BASE` and `AREA_TIGHT`. Return a dict with
   `p90_base, p50_base, p10_base, p90_tight, p50_tight, p10_tight, range_before,
   range_after, shrink_pct`, where each range is `P10 - P90` and
   `shrink_pct = (1 - range_after / range_before) * 100`.

Expose exactly: `sample_stoiip`, `appraisal_voi`, and `voi = appraisal_voi()`.

> **Think about it:** the appraisal shrinks the P10-P90 range by about a quarter
> and lifts P90 from ~30 (right at the threshold) to ~32 MMSTB. It moves the
> conservative case clear of the line the decision hangs on. If the well costs
> \$8 MM and clearing that threshold is what unlocks a development worth hundreds
> of millions, is the information worth buying? What if the base-case P90 were
> already 40, far above the line?

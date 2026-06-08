# Hints

## Hint 1

`sample_stoiip` is Project 4's Monte-Carlo with the area distribution made an
argument. Keep the draw order exactly as given; it is what makes the comparison
a controlled experiment:
```python
def sample_stoiip(area_args, seed, K=10000):
    rng = np.random.default_rng(seed)
    area = rng.triangular(*area_args, K)
    net = rng.normal(34, 3.5, K)
    phi = rng.normal(0.24, 0.025, K)
    sw = rng.normal(0.30, 0.05, K)
    bo = rng.normal(1.25, 0.05, K)
    return stoiip_of(area, net, phi, sw, bo)
```

## Hint 2

Run it twice (wide area, then tightened area) and read the percentiles.
`np.percentile(..., [10, 50, 90])` returns `[P90, P50, P10]` because the 10th
percentile is the conservative (low) STOIIP:
```python
base  = np.percentile(sample_stoiip(AREA_BASE,  seed, K), [10, 50, 90])
tight = np.percentile(sample_stoiip(AREA_TIGHT, seed, K), [10, 50, 90])
range_before = base[2]  - base[0]
range_after  = tight[2] - tight[0]
shrink_pct   = (1 - range_after / range_before) * 100
```

## Hint 3

The appraisal does two things the decision cares about: it shrinks the range by
~27%, and it lifts P90 from ~30 (sitting right on the threshold) to ~32 MMSTB.
Moving the conservative case off the line. P50 barely moves, because only the
*area* knowledge changed. That is the value-of-information case: if clearing the
30-MMSTB P90 is what unlocks a development worth hundreds of millions, an \$8 MM
well that buys you that clearance is cheap. If the base-case P90 were already 40,
far above the line, the same well would tell you nothing you needed, and would
not be worth drilling.

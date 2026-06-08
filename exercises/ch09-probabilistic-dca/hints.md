# Hints

## Hint 1

The whole task is reading three percentiles off `eur_samples` with
`np.percentile`. The only thing you have to get right is the mapping between a
P-label and a percentile index, and that mapping is `index = 100 - P` because
the convention is about *exceedance* (the probability of being **at least** that
big).

## Hint 2

So: `p90` is the **conservative** estimate (90% chance of beating it) and lives
at the **10th** percentile → `np.percentile(eur_samples, 10)`. `p50` is the
median → `np.percentile(eur_samples, 50)`. `p10` is the **optimistic** estimate
(only 10% chance of beating it) → `np.percentile(eur_samples, 90)`. If your
ordering comes out `p90 > p10`, you swapped the two indices.

## Hint 3

Wrap each percentile in `float(...)` and return the dict:

```python
def p_values(eur_samples):
    s = np.asarray(eur_samples, dtype=float)
    return {
        "p90": float(np.percentile(s, 10)),
        "p50": float(np.percentile(s, 50)),
        "p10": float(np.percentile(s, 90)),
    }

result = p_values(EUR_SAMPLES)
```

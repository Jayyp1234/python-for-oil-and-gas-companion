# Hints

## Hint 1

Split the indices into buckets once, then take the minimum of the per-bucket
means -- that is what an averaging chart would show as its lowest point:
```python
buckets = np.array_split(np.arange(len(day)), n_buckets)
mean_min = min(rate[b].mean() for b in buckets)
```

## Hint 2

The honest reduction is already written for you -- call `downsample` and read its
lowest kept sample:
```python
_, dr = downsample(day, rate, n_buckets)
minmax_min = float(dr.min())
```

## Hint 3

With a one-day outage injected, `minmax_min` is exactly `0.0` (the bucket holding
the outage keeps its lowest sample), while `mean_resample_min` stays near
1,000 bopd because the zero is averaged away. The gap is the whole lesson: the
shorter the event, the more averaging hides it -- a 1-day outage is invisible to
a mean chart, while a 30-day shut-in would drag enough buckets down to show.

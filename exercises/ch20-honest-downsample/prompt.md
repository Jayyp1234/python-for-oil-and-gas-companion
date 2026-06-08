## Exercise 20.2: Prove the Chart Is Honest
Take a well, inject a single one-day outage (set one day's rate to zero), and reduce the series both ways, mean-resampling and min/max decimation, to 100 buckets. Show that the mean curve's minimum stays well above zero while the min/max curve's minimum is exactly zero. By how many bopd does mean-resampling *hide* the outage? Why does this matter more for a 1-day event than a 30-day one?

---

A surveillance chart that averages its data into buckets will quietly erase the
one-day outage you are watching for. This exercise proves it: reduce a daily
series two ways and compare the lowest value each method lets you see.

The verified engine (`make_field`, `downsample`) is embedded under a
**do-not-edit** banner. Write **one function**:

```python
def reductions(day, rate, n_buckets=100):
    """Reduce a series to n_buckets two ways; return (mean_resample_min, minmax_min).
    mean_resample_min = the smallest bucket MEAN; minmax_min = the smallest sample
    the min/max decimation keeps."""
```

**Exact procedure:** split the indices into `n_buckets` with
`np.array_split(np.arange(len(day)), n_buckets)`. `mean_resample_min` is the
minimum over each bucket's **mean** rate. For `minmax_min`, call the embedded
`downsample(day, rate, n_buckets)` and take the **min** of the rates it returns.

At module level, take well **OD-002**, inject a one-day outage
(`rate[400] = 0.0`), and compute both, plus `hidden_by = mean_resample_min - minmax_min`.

Expose: `reductions`, `mean_resample_min`, `minmax_min`, `hidden_by`.

> **Think about it:** the outage drops the rate to zero for a single day. Mean-
> resampling averages that zero in with ~7 healthy neighbours, so the lowest bucket
> mean stays around 1,000 bopd -- the chart never dips. min/max decimation keeps
> the zero, so the outage is unmissable. Why does this gap matter more for a 1-day
> event than for a 30-day shut-in?

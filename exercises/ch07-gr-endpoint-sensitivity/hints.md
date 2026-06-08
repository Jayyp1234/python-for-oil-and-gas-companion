# Hints

## Hint 1

The gamma-ray index is just a rescale of GR onto `[0, 1]`: subtract the clean
endpoint, divide by the clean-to-shale span. Then clamp it so noise spikes
can't push Vsh below 0 or above 1.

## Hint 2

Use `np.clip(igr, 0.0, 1.0)` so the same code works on a scalar, a numpy
array, or a pandas Series, with no `if` branches. For the data-driven endpoints,
`pd.Series(gr).quantile(lo)` and `.quantile(hi)` give you the clean and shale
picks; return them as plain floats.

## Hint 3

```python
def vshale_linear(gr, gr_clean, gr_shale):
    return np.clip((gr - gr_clean) / (gr_shale - gr_clean), 0.0, 1.0)

def gr_endpoints(gr, lo=0.05, hi=0.95):
    s = pd.Series(gr)
    return float(s.quantile(lo)), float(s.quantile(hi))

def net_sand_ft(logs, gr_clean, gr_shale, vsh_cutoff=0.40, step_ft=STEP_FT):
    vsh = vshale_linear(logs["GR"], gr_clean, gr_shale)
    return int((vsh < vsh_cutoff).sum()) * step_ft
```

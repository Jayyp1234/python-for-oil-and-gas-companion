# Hints

## Hint 1

`tpr_for_size` is a thin loop over the embedded VLP. For each rate `q` you call
`tubing_performance(Pwh, depth, tubing_id, q)` with the *default* PVT arguments
(don't pass any oil_sg / gor / wc; the defaults are what the anchors were
computed with). Collect the results, in the same order as `rates`, into a
`np.array`:
```python
def tpr_for_size(tubing_id, rates, Pwh, depth):
    return np.array([
        tubing_performance(Pwh, depth, tubing_id, q) for q in rates
    ])
```

## Hint 2

Build the dictionary of curves with a comprehension over the four tubing sizes,
then index it to read the scalars the tests want:
```python
tpr_curves = {tid: tpr_for_size(tid, RATES, PWH, DEPTH) for tid in TUBING_IDS}
pwf_small_2000 = float(tpr_curves[1.995][1])   # index 1 -> RATES[1] == 2000 STB/d
pwf_large_2000 = float(tpr_curves[3.958][1])
pwf_small_4000 = float(tpr_curves[1.995][2])   # index 2 -> RATES[2] == 4000 STB/d
```
`RATES = np.array([500.0, 2000.0, 4000.0])`, so index 1 is the 2000-STB/d point
and index 2 is the 4000-STB/d point.

## Hint 3

Sanity-check the physics. At 2000 STB/d the small `1.995"` string should already
need *more* BHP (~3660 psi) than the wide `3.958"` string (~2749 psi). Friction
scales like `v^2 / d^5`, so the narrow pipe loses harder once the velocity is
high. Push the small string to 4000 STB/d and it needs ~5104 psi. If your
numbers come out flat across tubing sizes, you are probably overriding a default
PVT argument or returning a constant instead of calling the marcher for each
rate.

# Hints

## Hint 1

`compute_mse` is given and verified; you do not re-derive Teale's equation.
Your job in `mse_profile` is just the **units bridge**: field logs report WOB in
**klbf** (thousands of lbf), but `compute_mse` wants **lbf**. So multiply the
incoming `wob_klbf` by `1000`, then pass everything straight through:

```python
def mse_profile(torque, rpm, wob_klbf, rop, db=BIT_DIAMETER):
    wob_lbf = np.asarray(wob_klbf, dtype=float) * 1000.0
    return compute_mse(torque, rpm, wob_lbf, rop, db)
```

Sanity check: a single point `mse_profile([3000],[120],[25.0],[40.0])[0]` should
be about `60233` psi. The rotary term `480*T*RPM/(Db^2*ROP)` is ~59792 and the
WOB term `4*WOB_lbf/(pi*Db^2)` is only ~441.

## Hint 2

`flag_inefficient` is a single vectorized comparison. The book's threshold is
"MSE exceeds 3× the rock strength", so use a **strict** greater-than against
`factor * ccs_arr` and return the boolean array:

```python
def flag_inefficient(mse_arr, ccs_arr, factor=3.0):
    return np.asarray(mse_arr) > factor * np.asarray(ccs_arr)
```

Wrapping both sides in `np.asarray` keeps it working whether the inputs are
pandas Series or plain arrays, and guarantees a real `bool`-dtype result.

## Hint 3

Assemble the outputs straight from the `well` DataFrame, in this order:

```python
mse_arr = mse_profile(well["Torque (ft-lbs)"], well["RPM"],
                      well["WOB (klbf)"], well["ROP (ft/hr)"])
mse_mean = float(np.mean(mse_arr))
ccs_arr = ccs_estimate(well["Depth (ft)"])
inefficient_mask = flag_inefficient(mse_arr, ccs_arr)
inefficient_pct = float(inefficient_mask.mean() * 100)
```

`mse_mean` should land near `144,552` psi and `inefficient_pct` near `91.7%`.
If `mse_mean` comes out ~1000× too small, you forgot the klbf→lbf conversion;
but note that conversion changes MSE only slightly here (the WOB term is tiny),
so do not rely on the mean alone; the single-point and array recompute tests
will catch a wrong conversion precisely.

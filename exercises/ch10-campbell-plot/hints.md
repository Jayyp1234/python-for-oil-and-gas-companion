# Hints

## Hint 1

The whole exercise leans on one identity: for a reservoir with no aquifer and
no gas cap, `F = N * Et` where `Et = Eo + Efw`. So `F / Et` *is* the OOIP `N`.
Start by calling the provided helper and pulling out the three terms you need:
`F, Eo, Eg, Efw, Rp, dP = calculate_mbe_terms(...)`. You only use `F`, `Eo`,
and `Efw`.

## Hint 2

At `t = 0` the reservoir is at initial pressure: nothing has been produced
(`F = 0`) and nothing has expanded (`Et = 0`), so `F / Et` is `0 / 0`. Drop
that first survey. Form `Et = Eo + Efw`, then return the *sliced* arrays:
```python
np_prod   = np.asarray(Np, float)[1:]
f_over_et = (F / Et)[1:]
return np_prod, f_over_et
```
You should get five values, all hovering around 50,000,000 STB.

## Hint 3

For the figure, plot the ratios against `Np` and add the reference line:
```python
fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(np_array, f_over_et, "o-", label="F / Et")
ax.axhline(np.mean(f_over_et), color="firebrick", linestyle="--", label="mean (≈ OOIP)")
ax.set_xlabel("Np (STB)"); ax.set_ylabel("F / Et (STB)")
ax.legend(); plt.show()
```
The graders count lines (data series + the `axhline` reference) and check that
the spread of `f_over_et` is under 1% of its mean; a flat line means depletion
drive with a consistent OOIP. If water were encroaching, the ratio would climb
across `Np`.

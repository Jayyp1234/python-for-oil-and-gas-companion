# Hints

## Hint 1

`water_cut` and `gor` are one-liners, but guard the denominator. Use
`water / total if total > 0 else 0.0`, and similarly check `oil_bopd > 0`
before dividing for GOR.

## Hint 2

For `first_month_wc_above`, `enumerate` and `zip` the oil and water lists
together. Return `i + 1` (months are 1-based) the first time
`water_cut(o, w) >= threshold`. Fall through to `return None`.

## Hint 3

Make the figure with `fig, axes = plt.subplots(2, 2, figsize=(12, 8))`,
then loop over `production.items()` and call `.plot()` on each of
`axes[0,0]`, `axes[0,1]`, `axes[1,0]`, `axes[1,1]`. One `.plot()` per well
per panel gives you four lines on each.

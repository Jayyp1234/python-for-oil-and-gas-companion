# Hints

## Hint 1

Rearrange `P = 0.052 × MW × TVD` algebraically to solve for `MW`.

## Hint 2

For TVD = 8,000 ft you should land near `mw_min ≈ 8.413 ppg` and
`mw_max ≈ 12.500 ppg`.

## Hint 3

For five evenly spaced values across `[mw_min, mw_max]` use
`numpy.linspace(mw_min, mw_max, 5)` (then `.tolist()`), or compute the
step yourself: `step = (mw_max - mw_min) / 4`.

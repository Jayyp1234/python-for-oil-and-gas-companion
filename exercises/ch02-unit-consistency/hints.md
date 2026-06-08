# Hints

## Hint 1

Two `if / elif / else` blocks: one for the mud-weight unit, one for the
depth unit. In the `else` branch of each, `raise ValueError(...)`. Reject
the bad input *before* doing arithmetic.

## Hint 2

Conversions are one-line each:
- `mw_ppg = mud_weight / 119.826` (when `mw_unit == "kg/m3"`)
- `tvd_ft = tvd / 0.3048` (when `depth_unit == "m"`)

## Hint 3

Once everything is in oilfield units, the formula is
`return 0.052 * mw_ppg * tvd_ft`. The whole function is roughly 12
readable lines.

## Hint 4

Sanity-check yourself on the round trip: `(10, 10000, "ppg", "ft")` and
`(1198.26, 3048, "kg/m3", "m")` describe the same physical column. They
should produce the same psi within rounding tolerance, about
`5200 ± 1`. If they don't, one of your two conversions is wrong.

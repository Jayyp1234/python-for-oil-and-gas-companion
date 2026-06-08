# Hints

## Hint 1

Start by representing the inputs as a list of tuples:
`(name, p_surface, mw, tvd)`. Then you only need one transformation
function.

## Hint 2

`hydro = 0.052 * mw * tvd`, then `bhp = p_surface + hydro`, then
`hydro_pct = hydro / bhp * 100`.

## Hint 3

Build `scenarios` with a list comprehension over your inputs:
`[transform(*row) for row in inputs]`. Make sure each dict uses the
exact keys `name`, `bhp`, `hydro`, `hydro_pct`.

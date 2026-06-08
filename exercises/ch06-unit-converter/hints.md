# Hints

## Hint 1

Start with `out = df.copy()` so you never mutate the caller's frame. You'll
need to know which physical quantity each unit belongs to (depth, density,
porosity, temp) and the canonical unit for the chosen `target`.

## Hint 2

A small lookup beats a wall of `if`s: a `QUANTITY` dict (unit → quantity), a
`TARGET_UNITS` dict (target → {quantity: unit}), and a `CONV` dict keyed by
`(from_unit, to_unit)` holding the conversion lambda.

## Hint 3

For each `col, current` in `units`: look up the wanted unit
`TARGET_UNITS[target][QUANTITY[current]]`; if it differs from `current`,
apply `CONV[(current, wanted)]` to that column. If it's already the wanted
unit, leave it alone.

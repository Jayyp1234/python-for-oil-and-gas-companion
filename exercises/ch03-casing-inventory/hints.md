# Hints

## Hint 1

Each casing is a tuple: parentheses, not square brackets. The whole
program is a list of those tuples. The setting depth (last field) is what
you'll filter on.

## Hint 2

For `casing_at_depth(d)`, list-comprehend the candidates whose setting
depth is ≥ `d`, then pick the one with the *smallest* setting depth.
That's the next casing above (or at) your target.

## Hint 3

`min(candidates, key=lambda row: row[4])` returns the casing with the
shallowest setting depth among those that are still deep enough. Index 0
of that result is the name. Return `None` if no casing qualifies.

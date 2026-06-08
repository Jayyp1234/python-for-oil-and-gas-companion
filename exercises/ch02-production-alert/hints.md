# Hints

## Hint 1

Compute the fractional change once at the top:
`change = (current_rate - previous_rate) / previous_rate`. A 30 % drop is
`change < -0.30`; a 20 % rise is `change > 0.20`.

## Hint 2

Use a flat chain of `if / elif / else`. **No nesting needed**. The first
branch that matches wins, so put the highest-severity rules first. The
order in the prompt is the order of your conditions.

## Hint 3

The grader compares the returned string with `startswith()`, so it's fine
(and recommended) to append the well name as a suffix, e.g.
`f"Critical: Watered Out ({well_name})"`. The grader doesn't care about
the suffix.

## Hint 4

Boundary precision matters: the rules are written with *strict*
inequalities for "above" (`> 0.90`, `> 0.20`) and "more than X% below"
(`< -0.30`, `< -0.15`). Exactly 0.90, exactly -0.30 do *not* trigger.
The hidden tests check those boundaries.

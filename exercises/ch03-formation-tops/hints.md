# Hints

## Hint 1

`wells_with_formation` and `average_top_depth` both iterate the outer dict.
Use `formation in tops` to skip wells that never reached it (like OD-007
and E3000).

## Hint 2

`formation_at_depth`: collect every `(formation, top)` whose `top <=
depth_ft`, then take the one with the largest top. That's the formation
you're currently inside. If nothing qualifies, you're above the first top,
so return `None`.

## Hint 3

For the chart, loop over the formation names. For each, gather the x-index
and depth for the wells that have it, `ax.plot(xs, ys, marker="o",
label=formation)`, then `ax.invert_yaxis()` so deeper is lower.

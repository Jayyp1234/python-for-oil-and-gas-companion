# Hints

## Hint 1

`add_derived` should start with `out = df.copy()` so you never mutate the
caller's frame, then add the two columns with vectorised arithmetic on the
existing columns; no loops.

## Hint 2

Iterate wells with `for well, g in derived.groupby("well"):`. Each `g` is
that well's rows; plot `g["month"]` against the metric on the right panel.

## Hint 3

Keep a `colors = {well: hex}` dict and pass `color=colors[well]` on every
panel so a well is the same colour everywhere. Call
`fig, axes = plt.subplots(2, 2, ...)`; the panels are `axes[0,0]`,
`axes[0,1]`, `axes[1,0]`, `axes[1,1]`.

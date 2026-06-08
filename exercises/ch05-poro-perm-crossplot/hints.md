# Hints

## Hint 1

`ax.scatter(x, y, label="…")` adds one scatter group. Call it twice,
once per zone, and pass distinct `label=` strings so the legend can
tell them apart.

## Hint 2

`ax.set_yscale("log")`: permeability spans orders of magnitude even
within the same zone, so a linear scale would crush all the low-perm
points against the x-axis.

## Hint 3

After both scatters, finish with axis labels, title, `ax.legend()`, and
`ax.grid(True, which="both", alpha=0.25)` (which="both" gives you the
log-minor gridlines too).

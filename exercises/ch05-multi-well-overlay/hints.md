# Hints

## Hint 1

`df.groupby("well")` returns one (name, sub-DataFrame) pair per well.
Loop over it and call `ax.plot(group["month"], group["oil_bopd"], label=well)`
inside the loop.

## Hint 2

After the loop, finish the chart with `ax.set_xlabel`, `ax.set_ylabel`,
`ax.set_title`, and `ax.legend()`. The grader looks for all four.

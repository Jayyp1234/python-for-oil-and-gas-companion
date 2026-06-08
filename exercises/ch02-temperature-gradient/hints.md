# Hints

## Hint 1

For 0 to 15,000 ft in 500-ft steps, `np.arange(0, 15001, 500)` does the
trick (note the `15001`; `arange` is half-open on the right).

## Hint 2

`temps_f = t_surface_f + gradient_f_per_ft * depths` is the whole
calculation; NumPy multiplies the scalar gradient by every element of
`depths` automatically.

## Hint 3

Convert vectorised: `temps_c = (temps_f - 32) * 5 / 9`. Same shape, no loop.

## Hint 4

The 300 °F depth has a closed-form solution. Solve `300 = T_surface + G_T × depth`
for `depth`: `depth_300f = (300 - 80) / 0.014`. You should land near
**15,714 ft**, past the bottom of this well, which is itself a useful piece
of information.

## Hint 5

For the plot: `ax.plot(temps_f, depths, ...)` puts temperature on the
x-axis and depth on the y-axis. Then `ax.invert_yaxis()` for the
petroleum convention. Add the 300 °F reference with
`ax.axhline(depth_300f, color="#888", linestyle="--", label="300 °F")`,
and don't forget `ax.legend()` so the grader (and any human reader) can
see what the line represents.

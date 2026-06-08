# Hints

## Hint 1

For 13 evenly spaced depths between 0 and 12,000 ft, use
`np.linspace(0, 12000, 13)`. That gives steps of exactly 1,000 ft.

## Hint 2

NumPy lets you compute the whole pressure profile in one expression, with no
loop needed. With `depths` as a NumPy array, `0.052 * 8.5 * depths` returns
an array of the same shape, with each element multiplied through.

## Hint 3

Build the plot with the standard `fig, ax = plt.subplots()` pattern. Call
`ax.plot(pressure, depth, label="...")` once per mud weight. Plot pressure
on the x-axis and depth on the y-axis, *not* the other way around.

## Hint 4

Petroleum convention puts depth increasing downward. After plotting,
call `ax.invert_yaxis()` to flip it. Then `ax.set_xlabel(...)`,
`ax.set_ylabel(...)`, `ax.set_title(...)`, and `ax.legend()` finish the
chart so the grader (and any human reader) knows what they're looking at.

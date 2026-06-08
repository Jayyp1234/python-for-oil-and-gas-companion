# Hints

## Hint 1

`np.cumsum(rate * 30)` turns a daily-rate sampled monthly into cumulative
barrels (×30 ≈ days/month).

## Hint 2

The first index where a condition is met:
`int(np.argmax(cum_stb >= 100_000))`. `argmax` on a boolean array returns
the index of the first `True`.

## Hint 3

`ax.axvline(x, color="#888", linestyle="--")` draws a vertical line.
Pair it with `ax.text(x + 0.3, y, "100 kSTB", rotation=90)` to label
each milestone.

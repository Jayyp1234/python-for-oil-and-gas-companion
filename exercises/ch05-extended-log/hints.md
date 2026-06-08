# Hints

## Hint 1

`fig, axes = plt.subplots(1, 4, figsize=(12, 9), sharey=True)` gives you
four tracks in a row that share a single y-axis. Inverting the y-axis on
one ripples through the rest.

## Hint 2

For each track, plot the curve as a vertical-style log: x = the curve,
y = the depth. e.g. `axes[0].plot(gr, depth)`.

## Hint 3

`axes[1].set_xscale("log")` turns the resistivity track into a log
display. Set `axes[1].set_xlim(0.2, 200)` so it covers the typical
range.

## Hint 4

The hydrocarbon fill on the Sw track is one call:
```python
axes[3].fill_betweenx(depth, sw, 1.0, color="green", alpha=0.3,
                      label="HC-filled pore")
```
This shades the area between the Sw curve and the right edge (1.0).
The larger the green band, the more pore volume is filled with
hydrocarbons.

## Hint 5

`axes[0].invert_yaxis()` flips depth to increase downward. With
`sharey=True` it propagates to all four tracks.

# Hints

## Hint 1

`ax.scatter` accepts both `s=` (size) and `c=` (colour) as arrays the
same length as `x` / `y`. Together they encode two extra dimensions on
top of position.

## Hint 2

`s=field["oil_bopd"] / 5` keeps the bubbles a sensible size; experiment
with the divisor. `c=field["water_cut"]` plus `cmap="RdYlGn_r"` makes
green = low water cut, red = high.

## Hint 3

Save the scatter result so you can pass it to `fig.colorbar`:
```python
sc = ax.scatter(...)
cbar = fig.colorbar(sc, ax=ax)
cbar.set_label("Water cut")
```

## Hint 4

Annotate names with a small offset so they sit *next* to the bubble:
`ax.annotate(name, (lon, lat), xytext=(6, 6), textcoords="offset points")`.

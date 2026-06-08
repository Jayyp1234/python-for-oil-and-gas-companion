A **bubble map** is the fastest way to spot spatial patterns across a
field: high-water-cut wells clustering on one side, the field's biggest
producers concentrated near a structural high, etc.

The starter has 10 wells with `lat`, `lon`, `oil_bopd`, and
`water_cut`.

Build the map:

1. `ax.scatter(lon, lat, ...)`. Pass two visual encodings:
   - `s = oil_bopd / 5`: bubble size proportional to current rate
   - `c = water_cut`, `cmap="RdYlGn_r"`: colour by water cut
     (green = low, red = high; the `_r` reverses the default).
2. Add a **colour bar** with label `"Water cut"` (`fig.colorbar(...)`).
3. Annotate each well with its name (`ax.annotate(name, (lon, lat), ...)`).
4. Axis labels (`"Longitude"`, `"Latitude"`), title, light grid.

# Hints

## Hint 1

Sort and slice in one line:
`top10 = wells.sort_values("oil_bopd", ascending=False).head(10)`

## Hint 2

For colors, define a small function `color_for(wc)` that returns a hex
string per band. Then build the colors list with a comprehension:
`colors = [color_for(wc) for wc in top10["water_cut"]]`.

## Hint 3

After `ax.barh(...)`, call `ax.invert_yaxis()` so the highest-rate well
sits at the top; that's the convention for ranking charts.

## Hint 4

Value labels: iterate the bars and `ax.text(bar.get_width() + 30,
bar.get_y() + bar.get_height()/2, f"{rate:,} bopd", va="center")`.

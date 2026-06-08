# Hints

## Hint 1

Build the pipeline columns first, then everything else reads off them. Linear
Vshale uses GR endpoints from `logs["GR"].quantile(0.05)` and `0.95`; density
porosity uses `RHO_MATRIX=2.65`, `RHO_FLUID=1.0`; `PHIE = PHIA*(1 - VSHALE)`;
Archie `SW = ((A*RW)/(PHIE**M * RT))**(1/N)` only where `PHIE > 0.01`. `NET_PAY`
is the AND of the three cutoffs.

## Hint 2

To find continuous intervals, walk the boolean `NET_PAY` array. When you hit a
`True` at index `i`, extend `j` while the next sample is also `True`. That run
spans `DEPTH[i] .. DEPTH[j]`, so `top = DEPTH[i]`, `base = DEPTH[j] + step_ft`,
and `thickness = base - top`. Skip the run if `thickness < min_thickness_ft`;
that is what removes the sub-foot noise slivers from the wet sands.

## Hint 3

`zone_stats` selects `top <= DEPTH < base`, takes `mean()` of `PHIE` and `SW`
over those rows, and returns `hpt = thickness_ft * phie * (1 - sw)`. For
`rank_zones`, loop over `pay_zones(...)`, attach each zone's stats into a dict
like `{"top_ft": top, "base_ft": base, **zone_stats(logs, top, base)}`, then
`sort(key=lambda z: z["hpt"], reverse=True)`. With the canonical log only the
7400–7600 ft oil sand survives, so the list has one entry.

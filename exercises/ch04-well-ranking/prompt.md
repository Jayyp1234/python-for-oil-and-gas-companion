Which wells deserve attention first? Ranking needs a single score that
fairly combines metrics measured in different units. The standard recipe:
normalise every metric to a 0–100 scale, then take a weighted average.

The starter gives a `metrics` DataFrame with one row per well: `oil_bopd`
(higher is better), `water_cut` (lower is better), `gor_slope_abs` and
`fwhp_slope_abs` (the size of each trend; smaller means steadier, which is
better). Write four functions:

1. `normalize_higher_better(series)`: min→0, max→100:
   `(x − min) / (max − min) × 100`.
2. `normalize_lower_better(series)`: the inverse, so the smallest value
   scores 100: `(max − x) / (max − min) × 100`.
3. `composite_score(df, weights=DEFAULT_WEIGHTS)`: normalise each metric
   the right direction, then combine with the weights (oil 0.40, water cut
   0.30, GOR trend 0.15, FWHP trend 0.15).
4. `rank_wells(df, weights=DEFAULT_WEIGHTS)`: return the frame sorted by
   score descending, with a 1-based `rank` column.

Then draw a horizontal bar chart of the composite scores. Normalising is
what stops the metric with the biggest raw numbers (oil rate) from silently
dominating a score it shouldn't.

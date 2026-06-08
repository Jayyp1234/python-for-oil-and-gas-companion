# Hints

## Hint 1

Both normalisers are one vectorised expression over the Series. Higher-
better: `(s - s.min()) / (s.max() - s.min()) * 100`. Lower-better swaps the
numerator to `(s.max() - s)`.

## Hint 2

`composite_score` applies `normalize_higher_better` to `oil_bopd` and
`normalize_lower_better` to the other three (lower water cut and steadier
trends are better), then multiplies each by its weight and sums.

## Hint 3

`rank_wells`: copy the frame, add a `score` column, `sort_values("score",
ascending=False)`, `reset_index(drop=True)`, then set `out["rank"] =
out.index + 1` so the best well is rank 1.

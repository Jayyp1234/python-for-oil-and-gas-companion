# Hints

## Hint 1

The cost model is three lines per well: rate of penetration depends on both the
rock and the crew, and non-productive time stretches the calendar:
```python
rop  = 110 / hard * eff
days = (td / rop / 24) / (1 - npt)
cost = days * DAYRATE
```

## Hint 2

The two cost-per-foot measures differ only by whether you divide hardness back
out. The normalised one is the fair comparison:
```python
rows[wid] = dict(cpf=cost / td, cpf_norm=(cost / td) / hard, cost=cost)
```
Raw `cpf` punishes a well for being deep and hard; `cpf_norm` removes that and
leaves only what the crew controlled.

## Hint 3

Pick the worst by each measure with `max` and a key:
```python
raw_worst  = max(rows, key=lambda w: rows[w]["cpf"])       # -> "B"
norm_worst = max(rows, key=lambda w: rows[w]["cpf_norm"])  # -> "E"
```
They name different wells, and that is the headline: B only looks bad because it
drilled the hardest hole; E is the genuine underperformer (70% efficiency, 52%
NPT). If you re-rank after making E's rock as hard as the deepest well's, E stays
worst on the normalised measure, because the problem was never the rock, it was
how the hole was drilled. The lessons-learned report should name E, not B.

# Hints

## Hint 1

The score is the sum of the weights you meet; the misses are everything else:
```python
score = sum(w for k, w in rubric.items() if project.get(k))
missing = [k for k in rubric if not project.get(k)]
```
`project.get(k)` is falsy for both `False` and absent keys, so a missing key
counts as not met.

## Hint 2

The best next fix is the heaviest thing you are missing:
```python
return max(missing, key=lambda k: rubric[k]) if missing else None
```

## Hint 3

`MY_PROJECT` scores 40 and its biggest gap is `states_decision` -- worth 25
points and exactly the thing the book has hammered: end on a decision, not an
accuracy score. Note what is NOT in the rubric: model sophistication. Adding a
README (15) and a sentence about the decision (25) would lift this project from
40 to 80 -- hireable -- without touching the model. That is almost always the
cheapest path to a stronger portfolio.

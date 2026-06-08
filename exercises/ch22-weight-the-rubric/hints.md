# Hints

## Hint 1

Scoring under any rubric is the same sum -- just over whichever weights you pass:
```python
score = sum(rubric[k] for k in rubric if project.get(k))
return {"score": score, "hireable": score >= 80}
```

## Hint 2

The vendor rubric re-weights the same five criteria toward what a software shop
cares about, and still sums to 100:
```python
VENDOR = {"real_data": 10, "states_decision": 15, "reproducible": 30, "has_readme": 15, "has_tests": 30}
```

## Hint 3

`PROJECT` is missing only `has_tests`. Under the default rubric that costs 15
points (85, hireable); under the vendor rubric it costs 30 (70, not hireable).
Nothing about the project changed -- only who is reading it. That is the case for
tailoring: lead with the tests and reproducibility for a software vendor, with the
real-data decision story for an operator's subsurface team. Same work, framed for
the reader.

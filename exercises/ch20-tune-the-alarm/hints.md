# Hints

## Hint 1

A well is flagged when its feed has been silent for MORE than the threshold:
```python
count = int((kpis.days_stale > t).sum())
```

## Hint 2

Do that for every threshold and collect a dict with plain int keys:
```python
return {int(t): int((kpis.days_stale > t).sum()) for t in thresholds}
```

## Hint 3

You should see `{0: 4, 1: 1, 2: 1, 3: 0}`. The drop from 4 (threshold 0) to 1
(threshold 1) is the lesson: three wells reported a day late, which is normal,
and alarming on them trains the foreman to ignore the screen. Threshold 2
isolates the one feed that is genuinely dead. Too tight floods you with false
alarms; too loose (say 5 days) would let a stuck telemetry unit hide a well that
actually stopped producing.

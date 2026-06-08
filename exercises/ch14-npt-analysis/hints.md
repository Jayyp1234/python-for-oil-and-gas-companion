# Hints

## Hint 1

Every line in `OPS_LOG` is an `(activity, hours)` tuple. To split the time, loop
once and decide each line by membership in `productive`:
```python
productive_hours = sum(h for activity, h in ops_log if activity in productive)
total_hours = sum(h for activity, h in ops_log)
npt_hours = total_hours - productive_hours
```
Do not list the NPT activity names by hand. Anything that is *not* in
`productive` is NPT, including activities you have never seen (like `'reaming'`).

## Hint 2

The percentages are just the hour buckets normalized by the total:
```python
productive_pct = productive_hours / total_hours * 100
npt_pct = npt_hours / total_hours * 100
```
Because `npt_hours = total_hours - productive_hours`, the two percentages always
add up to `100`. Return all five values in a dict with the exact keys
`'productive_hours'`, `'npt_hours'`, `'total_hours'`, `'productive_pct'`,
`'npt_pct'`.

## Hint 3

Invisible lost time is the gap between how long the well actually drilled and how
long the best-in-class offset took for the same footage:
```python
actual = sum(h for activity, h in ops_log if activity in productive)
return actual - best_drill_hours
```
With 92 drilled hours and a 70-hour benchmark, `ilt_hours` is `22.0`. A positive
ILT means slow drilling; zero means you matched the benchmark; negative means you
beat it. Then expose `time_summary`, `productive_pct`, `npt_pct`, and `ilt_hours`
at module level so the tests can read them.

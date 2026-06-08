# Hints

## Hint 1

Walk the curves in order, appending an error and `continue`-ing on the first
problem each one has -- missing, then non-numeric, then null:
```python
if c not in payload: errors.append(f"missing curve: {c}"); continue
v = payload[c]
if isinstance(v, bool) or not isinstance(v, (int, float)): errors.append(f"{c} is not numeric"); continue
if v in (-999, -999.25): errors.append(f"{c} is a null sentinel (-999)"); continue
```
Check `bool` first -- in Python `True` is an `int`, so it would pass a numeric test.

## Hint 2

The unit rule must come BEFORE the generic range check, and only for RHOB:
```python
if c == "RHOB" and 1500 <= v <= 3100:
    errors.append(f"RHOB={v} looks like kg/m3 -- likely a g/cm3 unit mix-up"); continue
```
Put it ahead of the range check so 2350 gets the specific message instead of a
bare "out of range."

## Hint 3

Everything else falls through to the physical-range check:
```python
lo, hi = RANGES[c]
if not (lo <= v <= hi):
    errors.append(f"{c}={v} out of physical range [{lo}, {hi}]")
```
Now `RHOB=2350` reads as a unit mix-up while `RHOB=5.0` reads as out-of-range --
both rejected, but the first tells the engineer to check the units, which is the
difference between a five-minute fix and an hour of confusion.

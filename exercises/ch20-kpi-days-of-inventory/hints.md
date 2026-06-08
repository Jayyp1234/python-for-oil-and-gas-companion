# Hints

## Hint 1

Project each well's producing rate forward at its own 30-day decline. If the
decline is zero or negative, the well is not heading for the limit any time soon
-- return a large sentinel:
```python
d = r.decline_30d_pct / 100.0
if d <= 0 or r.last_rate <= econ:
    days = 99999
```

## Hint 2

Otherwise solve `last_rate * (1 - d)**t = econ` for the number of months `t`,
then convert to days:
```python
t_months = np.log(econ / r.last_rate) / np.log(1 - d)
days = int(round(t_months * 30))
```

## Hint 3

The closest well is just the minimum:
```python
closest = min(inventory, key=inventory.get)   # -> "OD-003"
```
OD-003 wins because a 27%/month decline burns inventory in ~9 months, while the
1-2%/month wells have years left. Days-of-inventory and the decline alert agree
*here* -- but a well already limping along at 60 bopd and declining 3%/month
would have very little inventory while never tripping a 10%-decline alarm. That
is the KPI's value: it combines *how fast* with *how close*.

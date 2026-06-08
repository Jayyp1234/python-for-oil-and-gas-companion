# Hints

## Hint 1

The two costs have completely different shapes -- one scales with volume, one is
flat:
```python
reqs = requests_per_day * 30                       # per month
managed = reqs / 1000 * managed_per_1k             # pay per 1,000 calls
self_hosted = instance_per_hr * 24 * 30 + ops_per_month   # always-on box + ops
```

## Hint 2

Break-even is the smallest volume where managed stops being cheaper. A binary
search keeps it exact and fast:
```python
lo, hi = 1, 100_000_000
while lo < hi:
    mid = (lo + hi) // 2
    c = monthly_cost(mid, **kw)
    lo, hi = (mid + 1, hi) if c["managed"] < c["self_hosted"] else (lo, mid)
return lo
```

## Hint 3

You should get ~55,000 requests/day. At the forecast of 8,000/day you are far
below it -- start managed (about \$48/month versus \$330). Watch the volume as it
grows toward 80,000/day; once you cross ~55,000 the always-on box wins, and that
is the moment to switch. Running the crossover first is how you avoid paying for
an idle instance all year.

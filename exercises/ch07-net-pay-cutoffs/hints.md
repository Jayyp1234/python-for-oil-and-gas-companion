# Hints

## Hint 1

A sample is pay only when it clears *all three* cutoffs. In pandas you combine
boolean Series with `&` (and wrap each comparison in parentheses). The result is
a boolean mask the same length as `logs`.

## Hint 2

`mask.sum()` counts the `True` values; that's the number of qualifying samples.
Each is `step_ft` feet thick, so `net_pay_ft = count * step_ft`. For the dollar
value, just multiply the feet by `per_ft`; nothing else.

## Hint 3

```python
def net_pay_ft(logs, vsh_max, phie_min, sw_max, step_ft=STEP_FT):
    pay = (logs["VSHALE"] < vsh_max) & (logs["PHIE"] > phie_min) & (logs["SW"] < sw_max)
    return int(pay.sum()) * step_ft

def pay_value_usd(net_pay_ft, per_ft=2_000_000):
    return net_pay_ft * per_ft
```

Run the three sets into `summary` and you'll see Tight ≤ Base ≤ Relaxed: looser
limits can only let more samples through.

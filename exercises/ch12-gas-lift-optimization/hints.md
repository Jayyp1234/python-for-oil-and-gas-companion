# Hints

## Hint 1

This is the chapter's "find the operating point" recipe with one twist: the TPR
is the *gas-lifted* one. Inside `gaslift_operating_rate`, rebuild the inverse
composite IPR exactly as the chapter's `ipr_Pwf` does:

```python
def ipr_pwf(q):
    qb = J * (Pe - Pb)
    qo_max = qb + J * Pb / 1.8
    if q <= qb:
        return Pe - q / J                      # linear above the bubble point
    frac = (q - qb) / (qo_max - qb)            # Vogel below it
    a, b, c = 0.8, 0.2, (frac - 1)             # 0.8*x^2 + 0.2*x + (frac-1) = 0
    disc = b**2 - 4*a*c
    if disc < 0:
        return 0.0
    x = (-b + np.sqrt(disc)) / (2*a)           # x = Pwf / Pb
    return max(x * Pb, 0)
```

## Hint 2

The operating point is where IPR pressure equals the gas-lifted TPR pressure.
Form a residual and hand it to `brentq` over `[50, qo_max*0.99]`. Wrap the rate
in `max(q, 1)` so the TPR never sees a zero rate, and catch `ValueError` (the
well may not flow at a given injection level):

```python
def residual(q):
    return ipr_pwf(q) - tpr_with_gas_lift(Pwh, depth, tubing_id, max(q, 1), gl_mscfd)

qo_max = J * (Pe - Pb) + J * Pb / 1.8
try:
    return brentq(residual, 50, qo_max * 0.99)
except ValueError:
    return 0.0
```

## Hint 3

For the economics, anchor everything to natural flow (`gl = 0`) and walk the
injection sweep:

```python
q_natural = gaslift_operating_rate(Pe, Pb, J, Pwh, depth, tubing_id, 0.0)
out = []
for gl in gl_values:
    q = gaslift_operating_rate(Pe, Pb, J, Pwh, depth, tubing_id, gl)
    oil_gain = q - q_natural
    net_value = oil_gain * oil_price - gl * gas_price
    out.append({"gl": gl, "q": q, "oil_gain": oil_gain, "net_value": net_value})
return out
```

Sanity check: `q_natural` lands near `794` STB/d, the 2000 Mscf/d rate near
`1372` STB/d, and the *gains* keep rising but with a falling slope. The first
slug of gas buys far more oil than the last. That flattening is the whole point
of the exercise.

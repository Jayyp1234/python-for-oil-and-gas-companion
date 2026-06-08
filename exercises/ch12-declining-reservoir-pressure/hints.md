# Hints

## Hint 1

The operating point is where inflow meets outflow: `ipr_pwf(q) == TPR(q)`. Build
the residual `r(q) = ipr_pwf(q) - tubing_performance(Pwh, depth, tubing_id, max(q, 1))`
and look for its zeros. The inverse composite IPR is linear above the bubble
point and Vogel below it:

```python
qb = J * (Pe - Pb)
qo_max = qb + J * Pb / 1.8
if q <= qb:
    return Pe - q / J
frac = (q - qb) / (qo_max - qb)
disc = 0.2**2 - 4*0.8*(frac - 1)
if disc < 0:
    return 0.0
x = (-0.2 + np.sqrt(disc)) / (2*0.8)
return max(x * Pb, 0.0)
```

## Hint 2

A J-shaped TPR can be crossed **twice**, so do not stop at the first root.
Scan the whole rate range and collect *every* crossing, then return the largest:

```python
qs = np.linspace(50, qo_max*0.99, 400)
rs = np.array([residual(q) for q in qs])
roots = []
for i in range(len(qs) - 1):
    if rs[i]*rs[i+1] < 0:
        roots.append(brentq(residual, qs[i], qs[i+1]))
return max(roots) if roots else 0.0
```

The lower root sits on the unstable liquid-loading limb; the **highest** root is
the stable rate the well actually flows at.

## Hint 3

The `0.0` branch is the whole point of the exercise. When the reservoir has
depleted far enough, the IPR drops below the *entire* TPR: `residual(q)` never
changes sign, `roots` is empty, and you return `0.0`. That is the
artificial-lift trigger: natural flow has ceased. `depletion_profile` is just
`np.array([stable_operating_rate(Pe, ...) for Pe in Pe_values])`. With the
embedded constants `rates[0]` should be about `8137` STB/d and `rates[-1]` about
`3119` STB/d, falling strictly the whole way down.

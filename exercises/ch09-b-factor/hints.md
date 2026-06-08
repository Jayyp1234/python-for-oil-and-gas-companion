# Hints

## Hint 1

`fit_b` is the hyperbolic fit from Exercise 9.1, but you only keep one number.
`curve_fit` returns `(popt, pcov)` where `popt = [qi, Di, b]` in the order the
parameters appear in `arps_hyperbolic(t, qi, Di, b)`. So the b-factor is the
**third** element, `popt[2]`. Pass `p0=[2000, 0.1, 0.5]` and
`bounds=([0, 0, 1e-6], [1e5, 5, 1])` so the fit can only hand back a physical
`b` in `(0, 1)`.

## Hint 2

`classify_b` is a plain `if`/`elif` ladder on four half-open ranges. Order them
from smallest to largest so each branch only has to check the upper edge:
`b < 0.3` first, then `b < 0.7`, then `b < 1.0`, and a final `else` for
`b >= 1.0` (the `'invalid: EUR diverges'` case. That's where `(1 - b)` in the
EUR integral hits zero or goes negative). Watch the boundaries: `0.3`, `0.7`,
and `1.0` each belong to the *upper* bucket.

## Hint 3

Wire it together at the bottom:

```python
b_od001 = fit_b(T, Q12)
verdict = classify_b(b_od001)
```

For OD-001 the fit lands at a b just under 0.3 (about 0.29), so `verdict`
should read `'exponential-like'`, a near-exponential decline, exactly what
you'd expect from a conventional Niger-Delta solution-gas-drive well rather
than a long-tailed shale horizontal. (Notice how close it sits to the 0.3
boundary. (Small data sets make the b-factor genuinely hard to pin down.)

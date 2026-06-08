# Hints

## Hint 1

The "marginal" gain is just the slope of the response curve, `dq/dG`. The
response is `q = q_base + a*G/(b+G)`. The constant `q_base` differentiates to
zero, so you only need the derivative of `a*G/(b+G)`. Use the quotient rule:

```
d/dG [ a*G/(b+G) ] = a * b / (b + G)**2
```

Write `marginal_gain(gas_inj, a, b)` as exactly that one-line formula. Because
it is plain arithmetic, it already works on a numpy array of injection rates:
no loop needed.

## Hint 2

To find where the marginal gain hits a target, set the formula equal to the
target and solve for `G`:

```
a*b / (b + G)**2 = target
(b + G)**2       = a*b / target
b + G            = sqrt(a*b / target)
G                = sqrt(a*b / target) - b
```

So `gas_rate_at_marginal(target_marginal, a, b)` returns
`np.sqrt(a*b/target_marginal) - b`.

## Hint 3

Assign the two output variables the tests read, using the embedded constants:

```python
marginals = marginal_gain(TEST_RATES, A_GAIN, B_HALF)          # array of 5
g_threshold = gas_rate_at_marginal(MARGINAL_THRESHOLD, A_GAIN, B_HALF)
```

Sanity check: `marginals` should start near `1.33` STB/Mscf at `G=100` and fall
monotonically to about `0.025` at `G=2000` (diminishing returns). The initial
slope at `G=0` is `a/b = 3.0`. `g_threshold` should be about `895` Mscf/d: the
point beyond which each extra Mscf of lift gas buys less than `0.1` STB of oil.

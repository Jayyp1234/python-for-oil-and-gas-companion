# Hints

## Hint 1

The operating rate is already solved for you: call the embedded
`find_operating_rate(Pe, Pb, J, Pwh, depth, tubing_id)`. It builds the inverse
composite IPR, wraps `tubing_performance` as the TPR, and roots
`IPR(q) - TPR(q)` with `brentq`. Your `q_op` is just that return value; do not
re-derive the root yourself.

## Hint 2

`Pwf_op` is the IPR pressure *at* `q_op`, read off the **same** inverse-IPR
closed form `find_operating_rate` uses internally. First the breakpoints:
```python
qb = J * (Pe - Pb)            # rate at the bubble point (undersaturated limit)
qo_max = qb + J * Pb / 1.8    # Vogel AOF on the saturated branch
```
Then the branch:
```python
if q_op <= qb:                       # straight-line (single-phase) branch
    Pwf_op = Pe - q_op / J
else:                                # saturated (Vogel) branch
    frac = (q_op - qb) / (qo_max - qb)
    x = (-0.2 + np.sqrt(0.04 - 3.2 * (frac - 1))) / 1.6
    Pwf_op = max(x * Pb, 0.0)
```
That `x` is the positive root of `0.8 x**2 + 0.2 x + (frac - 1) = 0`.

## Hint 3

Finish with the drawdown and the driver:
```python
drawdown = Pe - Pwf_op
return q_op, Pwf_op, drawdown
```
Then call it once on the Exercise 12.6 well and expose the named outputs:
```python
q_op, Pwf_op, drawdown = operating_point(PE, PB, J, PWH, DEPTH, TUBING_ID)
pwf_op = float(Pwf_op)
drawdown_psi = float(drawdown)
```
Sanity check: `q_op ~ 4120` STB/day, `pwf_op ~ 3411` psi, `drawdown_psi ~ 589`
psi. The decisive check is that the IPR pressure and the TPR pressure agree at
`q_op`; that equality *is* the operating point.

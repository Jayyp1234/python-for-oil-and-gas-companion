# Hints

## Hint 1

The "transition" is the bubble point. Above `Pb` the inflow is plain linear
Darcy flow, `q = J*(Pe - Pwf)`; below `Pb` gas comes out of solution and the
curve bends into Vogel's two-phase shape. The rate exactly at the bubble point
is the bubble-point rate:
```python
qb = J * (Pe - Pb)
```
So `transition_rate(Pe, Pb, J)` is a one-liner that returns `float(J*(Pe - Pb))`.
Do not touch the embedded `composite_ipr`; use it as given.

## Hint 2

Build the curve and read off the anchors with the embedded function:
```python
q_transition = transition_rate(PE, PB, J)          # 14000 STB/day
PWF_CURVE = np.linspace(0, PE, 300)
q_curve = composite_ipr(PE, PB, J, PWF_CURVE)
qo_max = float(q_transition + J * PB / 1.8)         # composite AOF = 34000
q_at_zero = float(composite_ipr(PE, PB, J, [0.0])[0])
q_above_pb = float(composite_ipr(PE, PB, J, [4000.0])[0])
```
Note `composite_ipr` wants an array-like for `Pwf_array`, so pass a one-element
list `[0.0]` and take element `[0]`.

## Hint 3

Sanity-check the numbers. With `PE=5000`, `PB=3600`, `J=10`:
`q_transition = 10*(5000-3600) = 14000`; `qo_max = 14000 + 10*3600/1.8 = 34000`;
and `q_at_zero` must equal `qo_max` (the rate at zero BHP *is* the absolute open
flow). `q_above_pb` is in the linear region (4000 psi > Pb), so it is
`10*(5000-4000) = 10000`. The two branches meet at `Pwf = Pb` with no jump.
That continuity is what makes it a *composite* IPR.

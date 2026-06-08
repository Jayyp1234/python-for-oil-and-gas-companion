# Hints

## Hint 1

Looping is an *additive-capacity* trick: two pipes between the same inlet and
outlet pressures simply add their flow rates. So the loop only has to carry the
**deficit**, not the whole demand:
```python
q_loop = q_demand - q_existing   # 180 - 120 = 60 MMscf/d
```
You never need the loop to match the existing line; just the shortfall.

## Hint 2

Weymouth capacity scales as `q ~ sqrt(D**(16/3)) = D**(8/3)` at fixed `P1`,
`P2`, and length. To find the diameter that delivers a target capacity, invert
that exponent (raise the capacity ratio to the `3/8` power):
```python
D_loop   = D_existing * (q_loop  / q_existing) ** (3/8)
D_single = D_existing * (q_demand / q_existing) ** (3/8)
```
`D_loop` uses the *deficit* ratio; `D_single` uses the *full-demand* ratio.

## Hint 3

Return all three in a dict and unpack them:
```python
return {'q_loop': q_loop, 'D_loop': D_loop, 'D_single': D_single}
...
ld = loop_design(D_EXISTING, Q_EXISTING, Q_DEMAND)
d_loop, d_single, q_loop = ld['D_loop'], ld['D_single'], ld['q_loop']
```
Sanity check: `q_loop` is `60.0`, `d_loop` is about `15.42` in (smaller than the
existing 20-inch line (that's the whole point of looping), and `d_single` is
about `23.28` in. Notice `d_single < D_EXISTING + d_loop`: because capacity grows
as `D**(8/3)`, two smaller pipes beat one pipe of their summed diameter, which is
why looping saves steel and money.

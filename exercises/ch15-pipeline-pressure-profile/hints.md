# Hints

## Hint 1

The key insight is that for gas flowing at a constant rate down a horizontal
pipe, it is **P²** that falls linearly with distance, not P. Start from the
node grid:
```python
x = np.linspace(0, L_miles, n_points)
```
`x[0]` is the inlet (0 miles) and `x[-1]` is the outlet (`L_miles`).

## Hint 2

Apply the closed form at every node. Because `P1**2 - (P1**2 - P2**2) * x / L`
is the *square* of the local pressure, take the square root:
```python
P = np.sqrt(P1**2 - (P1**2 - P2**2) * x / L_miles)
return x, P
```
Vectorized numpy works directly on the whole `x` array; no Python loop needed.
At `x=0` this gives `sqrt(P1**2) = P1`, and at `x=L` it gives `sqrt(P2**2) = P2`,
so the endpoints come out exactly on 1200 and 800.

## Hint 3

Then call it once and pull out the two scalar anchors:
```python
x_mi, p_psia = pressure_profile(P1, P2, L_MILES, N_POINTS)
p_mid = float(p_psia[50])    # mile 50
p_at_25 = float(p_psia[25])  # mile 25
```
Sanity check: `p_mid` should be about `1019.8` psia; notice it is **above** the
naive linear average `(1200 + 800) / 2 = 1000`. That gap is the convexity of the
square-root profile. In fact the exact midpoint equals `sqrt((P1**2 + P2**2)/2)`.
If you accidentally code a straight line `P1 - (P1-P2)*x/L`, `p_mid` collapses to
1000 and the hidden P²-linearity and convexity checks will fail.

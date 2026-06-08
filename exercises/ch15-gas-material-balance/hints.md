# Hints

## Hint 1

The temperature is the same for every data point, so compute the reduced
temperature ONCE before the loop:
```python
Ppc, Tpc = pseudo_critical_properties(gamma_g)
Tpr = (T_F + 459.67) / Tpc          # deg F -> deg R, then divide by Tpc
```
Only the pressure changes from row to row, so `Ppr = P / Ppc` and the Z-factor
get recomputed inside the loop.

## Hint 2

Build the `P/Z` column by walking the pressure list:
```python
PZ = []
for P in P_psia:
    Z = z_factor_DAK(P / Ppc, Tpr)
    PZ.append(P / Z)
```
`z_factor_DAK` takes the *reduced* pressure `Ppr = P / Ppc`, not the raw `P`.

## Hint 3

`numpy.polyfit(x, y, 1)` returns coefficients highest-degree first, so for a
straight line it is `(slope, intercept)`:
```python
slope, intercept = np.polyfit(Gp_bscf, PZ, 1)
G = -intercept / slope              # OGIP: where P/Z hits zero
return {'G_bscf': float(G), 'PiZi': float(intercept),
        'slope': float(slope), 'PZ': [float(x) for x in PZ]}
```
Sanity check: `slope` is negative, `G_bscf` comes out around `71` Bscf, and the
remaining reserves `G_bscf - GP[-1]` are about `41` Bscf. If OGIP is smaller than
`GP[-1] = 30`, you have the sign of `G` wrong; it is `-intercept / slope`, not
`intercept / slope`.

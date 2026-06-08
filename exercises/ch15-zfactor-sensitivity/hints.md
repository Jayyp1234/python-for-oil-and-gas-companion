# Hints

## Hint 1

`z_curve` is a thin wrapper around the two embedded functions. Start by getting
the pseudo-criticals for the gas: `Ppc, Tpc = pseudo_critical_properties(gas_sg)`.
Both come back from one call: `Ppc` in psia, `Tpc` in degrees Rankine.

## Hint 2

The DAK correlation works in *reduced* coordinates, so you must convert. The
temperature is the same for every pressure, so compute it once:
```python
Tpr = (T_F + 459.67) / Tpc      # deg F -> Rankine, then divide by Tpc
```
Then loop the pressures, dividing each by `Ppc` to get `Ppr`, and collect the
results into a numpy array:
```python
return np.array([z_factor_DAK(P / Ppc, Tpr) for P in pressures])
```

## Hint 3

For the two output variables:
```python
z_sg65 = z_curve(0.65, T_F, PRESSURES)

_sweep = np.arange(100.0, 10001.0, 100.0)
min_z_sg85 = float(np.min(z_curve(0.85, T_F, _sweep)))
```
Sanity check: `z_sg65` should start near `0.93`, dip slightly, then rise past
`1.0` toward `1.41` at 10000 psia (the curve is U-shaped: dip then rise).
`min_z_sg85` should land around `0.82`, the deepest sag of the heavy 0.85 gas.
If your Z values come out flat or above 1 everywhere, check that you converted
`T_F` to Rankine with `+ 459.67` before dividing by `Tpc`.

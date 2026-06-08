# Hints

## Hint 1

All six correlations are already defined for you; you only write the table
builder. Inside `gas_property_table`, first compute the values that do **not**
change with pressure, once, before the loop:

```python
Ppc, Tpc = pseudo_critical_properties(gamma_g)
T_R = T_F + 459.67
Tpr = T_R / Tpc
```

Then loop over the pressures in `P_range`.

## Hint 2

For each pressure `P`, the Z-factor comes first because every other property
needs it. Note the argument order: `z_factor_DAK` takes the **reduced** pressure
`P / Ppc`, not `P` itself:

```python
Z = z_factor_DAK(P / Ppc, Tpr)
Bg  = gas_fvf(P, T_F, Z)
rho = gas_density(P, T_F, Z, gamma_g)
mu  = gas_viscosity_lee(P, T_F, Z, gamma_g)
cg  = gas_compressibility(P, T_F, Z, gamma_g)
```

Collect each row as a dict whose keys are the exact column names, then build the
frame with `pd.DataFrame(rows)`. Do not round or format the numbers; the grader
reads the raw floats.

## Hint 3

The column names must match **character for character**, including the units:

```
'P (psia)', 'Z', 'Bg (rcf/scf)', 'rho (lb/ft3)', 'mu (cp)', 'cg (1/psi)'
```

After the function, build the table once and pull out the three scalars with
`.loc[row, column]`:

```python
props    = gas_property_table(P_RANGE, T_F, GAMMA_G)
z_2000   = float(props.loc[0, "Z"])              # first row, 2000 psia
bg_2000  = float(props.loc[0, "Bg (rcf/scf)"])
rho_4000 = float(props.loc[1, "rho (lb/ft3)"])   # second row, 4000 psia
```

Sanity check: `z_2000` should be about `0.9145`, `bg_2000` about `0.009173`
rcf/scf, and `rho_4000` about `11.05` lb/ft3. As pressure climbs, `Bg` falls and
`rho` rises.

## Exercise 15.2: Gas Property Module
Package the chapter's property functions into a single `gas_properties(P, T, gamma_g)` function that returns a dict of {Z, Bg, density, viscosity, cg} in one call, then add a `gas_property_table(P_range, T, gamma_g)` wrapper that returns a formatted DataFrame. Validate against published data for a 0.7 gravity gas at 250°F.

---

You'll assemble the chapter's gas-PVT toolkit into a single **property table**.
The six verified correlations are embedded for you; **do not modify them or
re-derive the physics.** The Sutton pseudo-criticals, the Dranchuk–Abou-Kassem
Z-factor, `gas_fvf`, `gas_density`, the Lee–Gonzalez–Eakin viscosity, and the
numerical `gas_compressibility` are all in scope already.

Your job is the one missing piece: the table builder.

Write `gas_property_table(P_range, T_F, gamma_g)` that returns a
**`pandas.DataFrame`** with **one row per pressure** in `P_range` and these
columns, in this exact spelling and order:

```
'P (psia)', 'Z', 'Bg (rcf/scf)', 'rho (lb/ft3)', 'mu (cp)', 'cg (1/psi)'
```

For each pressure `P`:

1. Get `Ppc, Tpc = pseudo_critical_properties(gamma_g)`.
2. `Tpr = (T_F + 459.67) / Tpc`.
3. `Z = z_factor_DAK(P / Ppc, Tpr)`.
4. `Bg  = gas_fvf(P, T_F, Z)`            → column `'Bg (rcf/scf)'`
5. `rho = gas_density(P, T_F, Z, gamma_g)` → column `'rho (lb/ft3)'`
6. `mu  = gas_viscosity_lee(P, T_F, Z, gamma_g)` → column `'mu (cp)'`
7. `cg  = gas_compressibility(P, T_F, Z, gamma_g)` → column `'cg (1/psi)'`

Store the raw `P` in `'P (psia)'` and the same `Z` you computed in `'Z'`. Keep
the numbers as floats (no rounding/formatting; the grader reads the raw values).

The embedded constants are the chapter's published validation case
(a 0.70-gravity gas at 250 °F):

```python
GAMMA_G = 0.70
T_F     = 250.0
P_RANGE = [2000.0, 4000.0, 6000.0]   # psia
```

Then build the table and expose these exact names the tests read:

```python
props    = gas_property_table(P_RANGE, T_F, GAMMA_G)   # the DataFrame
z_2000   = float(props.loc[0, 'Z'])
bg_2000  = float(props.loc[0, 'Bg (rcf/scf)'])
rho_4000 = float(props.loc[1, 'rho (lb/ft3)'])
```

> **Think about it:** as you walk up the pressure range, `Bg` should *fall*
> (gas compresses into less reservoir volume per scf) while `rho` *rises*. The
> ideal-gas skeleton `Bg = 0.02827 · Z · T_R / P` means `Bg · P / Z` is the same
> constant on every row, a quick sanity check that your Z is threaded through
> correctly. Why does `cg` shrink toward roughly `1/P` as pressure climbs?

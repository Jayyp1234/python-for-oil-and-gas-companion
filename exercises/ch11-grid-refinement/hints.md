# Hints

## Hint 1

A grid-refinement study is just the *same* simulation run at several resolutions.
Nothing about the reservoir changes between runs; only `nx`. So `metric_for_nx`
should build a fresh `Reservoir1D` for the given `nx`, add the one producer at
cell 0, run the depletion, and boil the final pressure field down to a single
number you can compare across grids. The average reservoir pressure,
`float(res.P.mean())`, is that number.

## Hint 2

Use the module-level constants so every grid sees an identical reservoir; only
`nx` differs:
```python
def metric_for_nx(nx):
    res = Reservoir1D(nx, LENGTH_FT, WIDTH_FT, HEIGHT_FT, K_MD, PHI,
                      CT_PSI, MU_CP, PI_PSI, Bo=BO)
    res.add_well(0, bhp_psi=BHP_PSI)
    res.run(DAYS, DT_DAYS)
    return float(res.P.mean())
```
`refine` is then a one-line dict comprehension:
```python
def refine(nx_list):
    return {nx: metric_for_nx(nx) for nx in nx_list}
```

## Hint 3

Set `metric_by_nx = refine(NX_LIST)`. The three average pressures should march
*downward* and *closer together* as the grid is refined: roughly 2504.2 psi
(nx=20), 2502.9 psi (nx=40), 2501.8 psi (nx=80). The convergence check is that
the last step moved the answer less than the first:
`abs(m[80] - m[40]) < abs(m[40] - m[20])`. If your numbers are not converging,
make sure each call really rebuilds the reservoir with the new `nx` (a stale or
reused `Reservoir1D` instance is the usual culprit).

# Hints

## Hint 1

The exponential integral is `scipy.special.expi` (already imported). The
line-source drawdown is a one-liner. Translate the formula directly:
```python
return -70.6 * q * B * mu / (k * h) * expi(-948.0 * phi * mu * ct * r**2 / (k * t))
```
The `expi(...)` term is negative (its argument is negative), so for a **producer**
you must pass `q < 0` to get a negative drawdown. If you pass a positive `q` you
will get a positive number; that would be a *buildup*, the wrong sign.

## Hint 2

`simulate_drawdown` is just "build, perforate, run, read a cell". The producer is
a **negative** rate at the innermost cell (cell 0 is the wellbore):
```python
res = Reservoir1D(nr, RW_FT, RE_FT, H_FT, K_MD, PHI, CT_PSI, MU_CP, PI_PSI, BO)
res.add_well(0, rate_stbd=-Q_STBD)
res.run(T_DAYS, DT_DAYS)
cell = int(np.argmin(np.abs(res.r - r_obs_ft)))   # res.r = block-center radii
return float(res.r[cell]), float(res.P[cell] - PI_PSI)
```
`res.r` holds the radius of every cell center, so `np.argmin(np.abs(res.r - r))`
finds the cell nearest your target radius.

## Hint 3

The one mistake that ruins the match: **units of time**. The simulator marches in
days (`T_DAYS = 3`), but the `948` constant in the Ei formula is the field-units
form for `t` in **hours**. Convert before you call it:
```python
sim_result = simulate_drawdown()
r_mid_ft, dP_sim_psi = sim_result
dP_ei_psi = ei_drawdown(r_mid_ft, T_DAYS * 24.0, -Q_STBD,
                        K_MD, PHI, MU_CP, CT_PSI, H_FT, BO)
rel_err = abs(dP_sim_psi - dP_ei_psi) / abs(dP_ei_psi)
```
With hours, `rel_err` is under 1 %. Leave it in days and you get ~16 %, a telltale
sign you forgot the `* 24`.

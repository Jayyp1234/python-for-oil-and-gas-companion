# Hints

## Hint 1

The closed-form hyperbolic EUR has a `(1 - b)` in the denominator, so it blows
up for `b >= 1`. That is exactly why `eur_hyperbolic(3000, 0.30, 1.4, 10)`
returns `nan`. You cannot book that. The modified model fixes it by capping the
decline at a terminal floor `Dmin` and switching to exponential, which gives a
finite area. You do not need the closed form here; just integrate the rate
curve `modified_hyperbolic` already produces.

## Hint 2

Inside `eur_modified`, build a fine grid and evaluate the rate. Keep `t_max`
long enough (e.g. 3000 months) that `q` actually drops below `q_abandon` for
the slowest tail (`Dmin = 0.003`); otherwise a too-short window clips the
integral and undercounts barrels:
```python
t = np.linspace(0.0, t_max, 6001)   # t_max default 3000
q = modified_hyperbolic(t, qi, Di, b, Dmin)
```
The well is only "producing" while `q >= q_abandon`. Mask to those points and
integrate just them; barrels below the economic limit do not count. `q` is in
bbl/day but `t` is in months, so multiply the trapz area by `DAYS_PER_MONTH`
(30.44) to get barrels:
```python
mask = q >= q_abandon
return float(np.trapz(q[mask], t[mask]) * DAYS_PER_MONTH)
```

## Hint 3

`compare_dmin` is a one-line dict comprehension over `dmin_list`:
```python
return {dmin: eur_modified(qi, Di, b, dmin) for dmin in dmin_list}
```
Then set `eur_by_dmin = compare_dmin(QI_BOPD, DI_PER_MONTH, B_FACTOR, DMIN_LIST)`.
Sanity check the ordering: a *lower* `Dmin` (0.003) means a flatter tail and the
*highest* EUR (~3.11M bbl), while `Dmin=0.01` gives the lowest (~2.02M bbl).

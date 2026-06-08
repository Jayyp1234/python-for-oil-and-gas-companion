# Hints

## Hint 1

The CFL limit is a single formula: no loop, no simulator instance needed. The
diffusivity constant `6.328e-3` is provided as `ALPHA`. The whole point of the
exercise is the *comparison*: this limit comes out as a small fraction of a day,
which is why an explicit scheme needs so many steps. The implicit `Reservoir1D`
you have been using sidesteps all of this; it is unconditionally stable.

## Hint 2

`cfl_limit` is the formula transcribed directly. Watch the `dx**2` and the `2*k`
in the denominator:
```python
def cfl_limit(phi, mu, ct, dx, k):
    return phi * mu * ct * dx ** 2 / (2.0 * k * ALPHA)
```
For the chapter case this evaluates to about `0.0474` days.

## Hint 3

`steps_per_year_explicit` divides the year by that tiny step and rounds **up**
(you cannot take a fractional final step), returning an `int`:
```python
def steps_per_year_explicit(phi, mu, ct, dx, k):
    return math.ceil(DAYS_PER_YEAR / cfl_limit(phi, mu, ct, dx, k))
```
Then set the three scalars: `dt_cfl_days = cfl_limit(PHI, MU_CP, CT_PSI, DX_FT, K_MD)`,
`n_explicit = steps_per_year_explicit(PHI, MU_CP, CT_PSI, DX_FT, K_MD)` (≈ 7700),
and `n_implicit = 365`. Sanity check: `n_explicit` should dwarf `n_implicit`,
that gap is the cost of explicit time-stepping.

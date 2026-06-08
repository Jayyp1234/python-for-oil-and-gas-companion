# Hints

## Hint 1

The permeability field is just a NumPy array, one value per cell. Start with the
clean sand everywhere, then overwrite the streak with the low value. Slicing does
it in one line:
```python
k = np.full(NX, K_SAND, float)
k[STREAK_START:STREAK_END] = K_STREAK   # cells 20..24 become 10 md
return k
```
`run_hetero` then hands that array straight to `Reservoir1D(...)` as the `k_md`
argument; the simulator already accepts a per-cell array.

## Hint 2

`run_hetero` is pure wiring: build the reservoir with the constants given, add the
two wells, run, and return the pressure array.
```python
res = Reservoir1D(NX, LENGTH_FT, WIDTH_FT, HEIGHT_FT, k_array,
                  PHI, CT_PSI, MU_CP, PI_PSI, Bo=BO)
res.add_well(0, rate_stbd=INJ_RATE_STBD)   # constant-rate injector at the inlet
res.add_well(NX - 1, bhp_psi=PROD_BHP_PSI) # constant-BHP producer at the outlet
res.run(DAYS, DT_DAYS)
return res.P
```
`dp_across` is one line: `return abs(p_psi[i1] - p_psi[i0])`.

## Hint 3

For `harmonic_T`, the boundary permeability is the **harmonic** mean of the two
adjacent cells, then scaled into a transmissibility exactly like the simulator's
`_T`:
```python
kh = 2 * k_array[i] * k_array[j] / (k_array[i] + k_array[j])
area = WIDTH_FT * HEIGHT_FT
dx = LENGTH_FT / NX
return BETA * kh * area / (MU_CP * dx)
```
At the 200|10 boundary that gives `kh = 2*200*10/210 ~ 19 md`, barely above 10,
nowhere near the 105 arithmetic average. That collapsed transmissibility is why the
pressure gradient across the five streak cells (~1665 psi) dwarfs the drop across an
equal span of open sand (~92 psi). Set `k_field`, `p_final`, `dp_streak_psi`, and
`dp_sand_psi` at module level so the tests can read them.

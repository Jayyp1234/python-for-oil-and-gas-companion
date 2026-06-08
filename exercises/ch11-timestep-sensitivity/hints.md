# Hints

## Hint 1

Each call to `final_pavg` is one self-contained simulation: build a **fresh**
model (so it starts at `PI_PSI`, not from a previous run's depleted state), drop
the producer on it, run, then average the pressure array. Always go through
`build_model()`; never reuse a model object between time steps, or later runs
would start from the wrong pressure.

## Hint 2

The producer is **BHP-controlled**, so add it with `bhp_psi=`, not `rate_stbd=`:
```python
def final_pavg(dt_days):
    m = build_model()
    m.add_well(cell=WELL_CELL, bhp_psi=BHP_PSI)
    m.run(SIM_DAYS, dt_days)
    return float(np.mean(m.P))
```
`m.P` is the per-cell pressure array after the run; `np.mean` gives the field
average. Wrap it in `float()` so the value is a plain Python float.

## Hint 3

`sweep` is a one-line dict comprehension, then call it with `DT_LIST`:
```python
def sweep(dt_list):
    return {dt: final_pavg(dt) for dt in dt_list}

pavg_by_dt = sweep(DT_LIST)
```
Sanity check the *direction* of the error: the implicit method is
unconditionally stable, so every `dt` returns a finite pressure between 1000 and
3000 psi, but the coarse `dt = 90` under-resolves the early transient and
**under-depletes** the field, so it reads the *highest* mean pressure
(~2275 psi), while the fine `dt = 1` reads the lowest (~2219 psi). If your values
*decrease* with `dt`, you have the physics backwards.

# Hints

## Hint 1

The base `Reservoir1D` is **sealed** (no-flow on both ends) so the only thing
that moves fluid is a well. The producer at `cell 0` just drains a finite tank,
and `Pavg` keeps falling. An aquifer is the opposite: an effectively infinite
body of water held at `Pi` that feeds the reservoir across the `x=L` boundary and
*holds the pressure up*. You do not change the matrix or the simulator; you add
one well. Think about which well type (rate vs BHP) and which cell pins a face to
a fixed pressure.

## Hint 2

A **rate** well injects/produces a fixed volume; a **BHP** well drives a cell
toward a target pressure through its Peaceman index. A constant-pressure
(aquifer) boundary at `x=L` is just a BHP well in the **last** cell (`sim.nx - 1`)
whose target is `sim.Pi`. With a near-wellbore radius (`AQ_RW_FT = 0.30`) and a
tiny skin, that well's index is large, so it can take or give whatever fluid is
needed to keep that cell at `Pi`:
```python
sim = make_reservoir()
sim.add_well(cell=0, rate_stbd=Q_PROD_STBD)          # always: the producer
if aquifer:
    sim.add_well(cell=sim.nx - 1, bhp_psi=sim.Pi,
                 rw_ft=AQ_RW_FT, skin=AQ_SKIN)        # constant-P boundary
```
When `aquifer` is False, add **no** boundary well: leave the model sealed.

## Hint 3

Run, then read the pressure field off `sim.P`:
```python
sim.run(days, dt_days)
return (float(sim.P.mean()), float(sim.P[-1]))
```
Then set `sealed = run_bc(False)` and `supported = run_bc(True)`. Sanity check:
with the aquifer the reservoir depletes *less*, so `supported[0]` (Pavg ≈ 3829
psi) is well above `sealed[0]` (≈ 2059 psi), and the boundary cell `supported[1]`
sits right at `Pi` (≈ 3979 psi, within ~1% of 4000). The sealed boundary cell, by
contrast, falls to ≈ 2111 psi because nothing holds it up.

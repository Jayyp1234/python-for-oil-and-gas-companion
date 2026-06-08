## Exercise 15.10: Integrated Gas Field Development
A gas field has estimated reserves of 500 Bscf. Design a development plan that includes: well deliverability (number of wells needed for a plateau rate of 200 MMscf/d), gathering system sizing, compression requirements, and a 200-km transmission pipeline to the delivery point. Present a cost estimate for the surface facilities.

---

This is the **capstone** for the gas-engineering chapter: chain four sizing
calculations into a single development plan for a 500-Bscf gas field on OML 58.
Every number you produce flows from a verified chapter tool; **do not invent or
"simplify" the correlations.** The verified `weymouth` (pipeline capacity) and
`compression_power` (gas horsepower) functions and the field constants are
embedded for you.

Write **one** function:

```python
def field_development(reserves_bscf, plateau_mmscfd, per_well_mmscfd,
                      recovery_factor, L_km, P_in, P_out, P_suction,
                      T_F, Z_avg, gamma_g) -> dict:
```

Build the plan in four steps:

1. **Well count.** `n_wells = ceil(plateau_mmscfd / per_well_mmscfd)`; round
   *up* so the wells can hold the plateau (an integer).
2. **Plateau life.** `recoverable_mmscf = recovery_factor * reserves_bscf * 1000`;
   `plateau_days = recoverable_mmscf / plateau_mmscfd`;
   `plateau_years = plateau_days / 365` (a float).
3. **Transmission pipeline.** Convert the length with `L_miles = L_km * 0.621371`.
   Search the standard line sizes `DIAMETERS = [24, 30, 36, 42, 48]` inches and
   pick the **smallest** `D` whose Weymouth capacity at the pipeline conditions
   meets the plateau, i.e. the smallest `D` with
   `weymouth(P_in, P_out, D, L_miles, gamma_g, T_F, Z_avg) >= plateau_mmscfd`.
   Call that `D_transmission` (inches).
4. **Compression station.** The field gas leaves the gathering header at
   `P_suction` and must be boosted to the pipeline inlet `P_in`. Size it with
   `station = compression_power(plateau_mmscfd, P_suction, P_in, T_F, Z_avg, gamma_g)`
   (note the argument order: rate, suction, discharge, suction temp, Z, gravity).

Return a dict with exactly these keys:

```python
{
    "n_wells":        n_wells,          # int
    "plateau_years":  plateau_years,    # float
    "D_transmission": D_transmission,   # inches, one of DIAMETERS
    "station":        station,          # the compression_power dict
    "total_hp":       station["Total HP"],
}
```

The OML-58 development constants are embedded:
`RESERVES_BSCF = 500.0`, `PLATEAU_MMSCFD = 200.0`, `PER_WELL_MMSCFD = 25.0`,
`RECOVERY_FACTOR = 0.80`, `L_KM = 200.0`, `P_OUT = 800.0` (delivery psia),
`P_IN = 1200.0` (pipeline inlet psia), `P_SUCTION = 600.0` (gathering header
psia, boosted up to `P_IN`), `T_F = 80.0`, `Z_AVG = 0.92`, `GAMMA_G = 0.65`.

Finally, run the plan once on the OML-58 constants and unpack the answers the
tests read:

```python
fd = field_development(RESERVES_BSCF, PLATEAU_MMSCFD, PER_WELL_MMSCFD,
                       RECOVERY_FACTOR, L_KM, P_IN, P_OUT, P_SUCTION,
                       T_F, Z_AVG, GAMMA_G)
n_wells        = fd["n_wells"]
plateau_years  = fd["plateau_years"]
d_transmission = fd["D_transmission"]
total_hp       = fd["total_hp"]
```

> **Think about it:** the plateau life is just volume conservation;
> `plateau_years * 365 * plateau_mmscfd` must equal the recoverable gas
> `recovery_factor * reserves_bscf * 1000`, no matter how you slice it. Pipeline
> capacity grows like `D^(8/3)` in Weymouth, so a small bump in plateau rate can
> force the next pipe size up. Why does picking the *smallest* adequate diameter
> matter for the capital cost, and what happens to the gradient if you under-size?

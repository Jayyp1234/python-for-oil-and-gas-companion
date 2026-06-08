# Hints

## Hint 1

This is a pipeline of four small calculations, each feeding the dict you return.
Do them in order and keep the units straight:

1. **Wells**, round *up*: `n_wells = math.ceil(plateau_mmscfd / per_well_mmscfd)`.
   8 wells at 25 MMscf/d each just clear the 200 MMscf/d plateau.
2. **Plateau life**: the recoverable gas is `recovery_factor * reserves_bscf * 1000`
   (Bscf → MMscf). Divide by the plateau rate for days, then by 365 for years.

## Hint 2

For the transmission line, the only correlation you need is the embedded
`weymouth`. Convert the length once (`L_miles = L_km * 0.621371`) and walk the
candidate sizes from smallest to largest, stopping at the first one that meets
the plateau:

```python
L_miles = L_km * 0.621371
D_transmission = None
for D in DIAMETERS:                       # [24, 30, 36, 42, 48]
    if weymouth(P_in, P_out, D, L_miles, gamma_g, T_F, Z_avg) >= plateau_mmscfd:
        D_transmission = D
        break                              # smallest adequate size = minimum cost
```

`break` is what makes it the *minimum* diameter; do not keep looping past the
first hit.

## Hint 3

The compressor lifts the field gas from the gathering header (`P_suction`) up to
the pipeline inlet (`P_in`). Mind the argument order of `compression_power`:
`(q_mmscfd, P_suction, P_discharge, T_suction_F, Z_avg, gamma_g)`, so discharge
is `P_in`:

```python
station = compression_power(plateau_mmscfd, P_suction, P_in, T_F, Z_avg, gamma_g)
return dict(n_wells=n_wells, plateau_years=plateau_years,
            D_transmission=D_transmission, station=station,
            total_hp=station["Total HP"])
```

Sanity check the base case: `n_wells == 8`, `plateau_years ≈ 5.48`,
`D_transmission == 24`, `total_hp ≈ 7767`. If the horsepower comes back ~35×
too big, you swapped suction and discharge or dropped the base-condition ratio.
Use the embedded `compression_power` exactly as given.

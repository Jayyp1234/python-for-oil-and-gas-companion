# Hints

## Hint 1

`mbe_terms` is a thin wrapper: call the provided `calculate_mbe_terms(...)` with
the canonical arrays in order: `P_psi, Np_stb, Gp_scf, Wp_stb, Bo, Bg, Rs, Bw,
Boi, Bgi, Rsi, Swi, cw, cf, Pi`, and pack the first four returns into a dict:
`{"F": F, "Eo": Eo, "Eg": Eg, "Efw": Efw}`. Don't drop any points here; the full
6-element arrays go out. Note that `calculate_mbe_terms` returns
`F, Eo, Eg, Efw, Rp, dP`. `Eg` is third, before `Efw`.

## Hint 2

In `ooip_with_gascap`, build the Havlena–Odeh regression variable
`x = Eo + Efw + m*Eg`, then fit `F` against `x` through the origin. Skip the
`t = 0` point: at initial pressure both `F` and `x` are zero, so use `x[1:]`
and `F[1:]`. The helper `ooip_through_origin(x, F)` returns `(N, r2)`; you only
need `N`, so `return float(N)`. With `m = 0.4` you should land near
6.55 MM STB; with `m = 0` near 50 MM STB.

## Hint 3

`compare_gascap` calls `ooip_with_gascap` twice on the same terms: once with
`m = M_GASCAP` (0.4) and once with `m = 0.0`, and returns
`{"n_with_cap": ..., "n_no_cap": ..., "overestimate": n_no_cap - n_with_cap}`.
The sign is the whole lesson: `Eg` is positive, so `m*Eg` makes `x` larger at
every step, which *lowers* the through-origin slope. That is why
`n_with_cap < n_no_cap`: ignoring a real gas cap overestimates OOIP. Finally
set `result = compare_gascap()`.

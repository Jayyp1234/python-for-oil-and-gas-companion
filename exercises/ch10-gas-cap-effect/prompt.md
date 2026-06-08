# Gas-Cap Effect on OOIP: OML 58 block "Egret-D"

The material-balance equation (MBE) is an accounting identity: the reservoir
*underground withdrawal* `F` must equal the *expansion* of everything left
behind. For a reservoir with a gas cap, the Havlena–Odeh straight-line form is

```
F = N * (Eo + Efw + m * Eg)
```

where

- `F`   (underground withdrawal, RB): `Np*(Bo + (Rp - Rs)*Bg) + Wp*Bw`
- `Eo`  (oil + dissolved-gas expansion, RB/STB): `(Bo - Boi) + (Rsi - Rs)*Bg`
- `Efw` (rock + connate-water expansion, RB/STB)
- `Eg`  (gas-cap expansion per unit *m*, RB/STB): `Boi/Bgi * (Bg - Bgi)`
- `m`   (gas-cap size): reservoir gas-cap pore volume / oil-zone pore volume
- `N`   (OOIP, STB): the slope of `F` against the expansion group.

The **Egret-D** block on **OML 58** has a known gas cap, `m = 0.4`. As pressure
drops, the gas cap swells, so `Bg` rises with declining pressure, and the
`m*Eg` term is no longer negligible. The pressure/production history is already
defined for you (`P_psi`, `Np_stb`, `Bo`, `Rs`, `Bg`, ...).

A junior engineer fits the data with **no gas-cap term** (`m = 0`) and reports
an OOIP. You are asked to redo it **with the gas cap** (`m = 0.4`) and show what
ignoring a real gas cap does to the estimate.

Write three functions:

- `mbe_terms()` -> a **dict** with arrays `F`, `Eo`, `Eg`, `Efw` (each length 6),
  computed from the canonical data with `calculate_mbe_terms(...)` (already
  provided, so call it). Skip nothing here; return the full 6-point arrays.

- `ooip_with_gascap(F, Eo, Efw, Eg, m)` -> a **float** OOIP. Build the
  regression variable `x = Eo + Efw + m*Eg`, then fit `F` against `x` **through
  the origin**, skipping the `t = 0` point (where `F = 0` and `x = 0`). Use the
  provided `ooip_through_origin(x, F)` helper, which returns `(N, r2)`; return
  just `N`.

- `compare_gascap()` -> a **dict**:

  | key            | value                                                  |
  |----------------|--------------------------------------------------------|
  | `n_with_cap`   | `ooip_with_gascap(..., m=0.4)`                         |
  | `n_no_cap`     | `ooip_with_gascap(..., m=0.0)`                         |
  | `overestimate` | `n_no_cap - n_with_cap` (STB the junior over-books)   |

Then call `compare_gascap()` and store the result in `result`.

**The physics you must surface.** `Eg = Boi/Bgi*(Bg - Bgi)` is **positive and
grows** as `Bg` rises. Adding `m*Eg` makes the regression variable `x` *larger*
at every pressure step. Fitting `F` against a larger `x` through the origin
gives a **smaller slope**, so `n_with_cap < n_no_cap`. In plain terms:

> **Ignoring a real gas cap OVERESTIMATES OOIP.** The gas cap is doing some of
> the producing: its expansion supplies energy and volume that the no-cap fit
> mistakenly attributes to a larger oil zone. Book the gas cap, and the honest
> oil-in-place comes down.

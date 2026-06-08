# Undersaturated Reservoir OOIP: Havlena-Odeh straight line

Reservoir **D-Block** on **OML 58** is a clean undersaturated oil reservoir: the
bubble point sits at **2,800 psi** and the whole pressure-production history runs
**above** it (4,000 -> 3,000 psi). No free gas evolves, so the solution GOR holds
at `Rsi = 600` SCF/STB throughout and `Gp = Np * Rsi`. There is no water
production and no aquifer support; this is a candidate **depletion-drive**
reservoir, and management wants an independent OOIP before booking reserves.

The **Havlena-Odeh** method rearranges the general material-balance equation into
a straight line. With no gas cap and no water influx, the only energy is fluid +
rock expansion, so

```
F = N * (Eo + Efw)
```

where `F` is the underground withdrawal (RB), `Eo` is the oil + dissolved-gas
expansion, and `Efw` is the rock + connate-water expansion. Plot `F` (y) against
`Eo + Efw` (x) and the points fall on a line **through the origin** whose slope is
the OOIP `N` in STB. A tight fit (R^2 near 1) is your evidence that the model,
pure depletion, is the right one.

> **Watch the Bo trend.** Above the bubble point the oil has *no* free gas to
> lose, so as pressure drops the oil **expands** and `Bo` **increases** (it peaks
> at the bubble point). That makes `Eo = (Bo - Boi) + (Rsi - Rs) * Bg` **positive
> and rising**. If your `Eo + Efw` comes out negative, your `Bo` trend is upside
> down.

## Initial conditions (D-Block)

| quantity | value |
|----------|-------|
| `Boi`    | 1.31000 RB/STB |
| `Bgi`    | 0.00087 RB/SCF |
| `Rsi`    | 600 SCF/STB |
| `Swi`    | 0.22 |
| `cw`     | 3.2e-6 psi⁻¹ |
| `cf`     | 5.0e-6 psi⁻¹ |
| `Bw`     | 1.02 RB/STB (constant) |
| `Pi`     | 4000 psi |

The pressure-production table (`Wp = 0` everywhere, `Bg = 0.00090` constant above
`Pb`, `Rs = 600` constant above `Pb`) is given in `starter.py`. Note that the
`t = 0` row has `Np = 0`, so its `F` and `Eo + Efw` are both zero; it sits exactly
on the origin and carries no information for the fit. **Skip it.**

Two helpers are already provided in `starter.py` (copy them verbatim, do not
rewrite them):

- `calculate_mbe_terms(...)` -> `(F, Eo, Eg, Efw, Rp, dP)` as arrays over all
  pressure steps.
- `ooip_through_origin(x, F)` -> `(N, r2)`, the least-squares slope through the
  origin and its R^2.

Write:

```
estimate_ooip(P, Np, Gp, Wp, Bo, Bg, Rs, Bw, Boi, Bgi, Rsi, Swi, cw, cf, Pi)
    -> (ooip_stb, r2)
```

Inside it: call `calculate_mbe_terms(...)`, build `x = Eo + Efw`, **drop the first
(t = 0) row** from both `x` and `F`, then call
`ooip_through_origin(x_skip, F_skip)` and return `(float(N), float(r2))`.

Call `estimate_ooip(...)` on the D-Block arrays and store the tuple in `result`.

You should find **OOIP ≈ 50,000,000 STB** with **R² > 0.999**, a near-perfect
straight line through the origin. Because `Rp - Rs = 0` above the bubble point,
the gas term in `F` cancels and `F` collapses to `Np * Bo`; the slight upward
expansion of the oil plus the rock/water squeeze is exactly enough to push out
the produced barrels from a 50-MMSTB tank. The drive ratio `F / (Eo + Efw)` is
essentially flat at `N` across every step: the textbook signature of a pure
**depletion-drive** reservoir with no aquifer and no gas cap.

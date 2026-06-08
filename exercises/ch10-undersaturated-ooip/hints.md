# Hints

## Hint 1

Don't reinvent the physics; the two helpers `calculate_mbe_terms(...)` and
`ooip_through_origin(x, F)` are already in your file. Your job is just to wire
them together. Call `calculate_mbe_terms(...)` with all fifteen arguments, unpack
`F, Eo, Eg, Efw, Rp, dP`, and build the Havlena-Odeh x-axis as `x = Eo + Efw`.

## Hint 2

The very first row is `t = 0`: `Np = 0`, so both `F` and `Eo + Efw` are exactly
zero, so that point sits on the origin and tells the fit nothing. **Slice it off**
before fitting: pass `x[1:]` and `F[1:]` to `ooip_through_origin`. If your OOIP
comes out a bit low or your R^2 dips, you probably left the origin row in.

## Hint 3

Put it together:

```python
F, Eo, Eg, Efw, Rp, dP = calculate_mbe_terms(P, Np, Gp, Wp, Bo, Bg, Rs, Bw,
                                              Boi, Bgi, Rsi, Swi, cw, cf, Pi)
x = Eo + Efw
N, r2 = ooip_through_origin(x[1:], F[1:])
return float(N), float(r2)
```

Then set `result = estimate_ooip(P_psi, Np_stb, Gp_scf, Wp_stb, Bo, Bg, Rs, Bw,
Boi, Bgi, Rsi, Swi, cw, cf, Pi)`. You should land on **N ≈ 50,000,000 STB** with
**R² > 0.999**. Sanity check: `Eo + Efw` must be **positive and rising**; above
the bubble point `Bo` increases as pressure falls, so the oil is expanding.

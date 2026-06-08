# Hints

## Hint 1

`bg_rcf_scf` takes an *already-computed* `Z`; you do not call `z_factor`
inside it. Just plug into `Bg = 0.02829 * Z * (T_F + 460) / P`. The `+ 460`
converts °F to °R; forgetting it is the most common slip here.

## Hint 2

`analyze` is the glue: first `z = z_factor(gamma_g, P, T_F)` (note the
argument order (gravity, pressure, temperature), then
`bg = bg_rcf_scf(z, T_F, P)`, then `res = reservoir_volume_rcf(gas_scf, bg)`.
Return them as `{"z": z, "bg": bg, "res_volume_rcf": res}` using exactly those
keys.

## Hint 3

Call `analyze(50e9, 0.72, 220, 4500)` for `initial` and
`analyze(50e9, 0.72, 220, 2000)` for `depleted`. The expansion is the ratio of
the two `Bg` values: `expansion_ratio = depleted["bg"] / initial["bg"]`. Since
`Bg` grows as pressure falls (the gas decompresses into the reservoir), this
ratio comes out around 2, well above 1.

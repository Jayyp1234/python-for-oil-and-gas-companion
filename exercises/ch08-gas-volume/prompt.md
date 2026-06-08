A dry-gas pool on OML 58 holds **50 Bscf** (50e9 standard cubic feet) of gas
at initial conditions of **Pi = 4500 psia** and **T = 220 °F**, with a gas
specific gravity of **gamma_g = 0.72**. Before you size the gathering line and
book the reserve, you need the *reservoir* volume that gas actually occupies,
and how much it swells as the field is drawn down.

Standard cubic feet are measured at surface conditions; in the reservoir each
SCF takes up far less room because it is compressed. The bridge is the gas
formation volume factor `Bg`, which depends on the deviation factor `Z`:

> `Bg = 0.02829 * Z * (T_F + 460) / P`  (reservoir cubic feet per SCF, T in °R)

The `z_factor(gamma_g, P_psia, T_F)` correlation (Dranchuk–Abou-Kassem, with
the Standing pseudocritical correlations) is **provided**: call it, don't
re-derive it.

Write three functions:

- `bg_rcf_scf(z_factor_val, T_F, P)`: apply the `Bg` formula above. It takes
  an *already-computed* Z, the temperature in °F, and pressure in psia.
- `reservoir_volume_rcf(gas_scf, bg)`: `gas_scf * bg`, the reservoir cubic
  feet occupied by `gas_scf` standard cubic feet at that `Bg`.
- `analyze(gas_scf, gamma_g, T_F, P)`: tie it together. Compute `Z` from
  `z_factor`, then `Bg`, then reservoir volume, and return a dict
  `{"z": ..., "bg": ..., "res_volume_rcf": ...}`.

Then evaluate the pool at two pressures (same temperature, same `gamma_g`):

- `initial = analyze(50e9, 0.72, 220, 4500)`
- `depleted = analyze(50e9, 0.72, 220, 2000)`

As pressure falls the gas **expands**: `Bg` grows, so the same standard volume
fills more reservoir space. Store the expansion as
`expansion_ratio = depleted["bg"] / initial["bg"]`; it should come out greater
than 1.

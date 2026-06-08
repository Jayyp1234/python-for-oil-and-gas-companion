The OML 58 associated gas (`gamma_g = 0.65`) feeds the field's gas-lift and
sales-gas accounting. Both jobs need the **gas compressibility factor Z**, the
correction that turns the ideal-gas law into something that actually balances at
reservoir and surface conditions. Z is never a single number: it lives on a
**P-T surface**, and the engineer who books gas volumes needs to know where on
that surface the gas behaves *least* ideally.

You'll build a Z-factor lookup table with the **Dranchuk-Abou-Kassem (DAK)**
correlation, then find the worst-case (most non-ideal) corner of it.

The DAK machinery is already provided for you: `pseudocritical_properties`,
`z_factor_DAK`, and `z_factor(gamma_g, P_psia, T_F)`. Do **not** re-derive them.
Your job is to drive them across a grid and reason about the result.

Write two functions:

- `z_table(pressures, temps_f)`: return a `dict` keyed by `(P, T)` tuples mapping
  to the DAK Z at gas gravity `GAMMA_G = 0.65`. Build it over every pressure in
  `pressures` and every temperature in `temps_f`. Use `(int(P), int(T))` for the
  keys so they look up cleanly.
- `max_deviation(table)`: scan the table and return the single
  `(P, T, Z)` tuple whose Z is **furthest from 1.0** (largest `|Z - 1|`). This is
  the corner where the gas is most non-ideal, where assuming `Z = 1` would cost
  you the most barrels-equivalent.

Then evaluate over the field's screening grid:

- `PRESSURES = range(500, 6001, 500)`  (500, 1000, ... 6000 psia)
- `TEMPS_F   = [150, 200, 250]`        (degrees Fahrenheit)

Store the built table in `z_grid` and the worst corner in `worst` as a
`(P, T, Z)` tuple.

Physics to expect: along any temperature row, Z starts near 1 at low pressure,
**dips below 1** through the mid-pressure range as the gas compresses more than
ideal, then climbs **back above 1** at high pressure as repulsion dominates. The
*coldest* row (150 F) dips the deepest (colder gas is more non-ideal), so the
worst corner lands on the 150 F row.

## Exercise 10.3: Drive Mechanism Diagnosis
Using the data from Exercise 10.2, calculate $F/E_t$ at each pressure step and plot it against cumulative production. Is the trend stable, rising, or falling? What does this tell you about the drive mechanism?

---

The material-balance equation does more than count barrels: read it the right
way and it **diagnoses the reservoir's drive mechanism**. The trick is the ratio
of underground withdrawal `F` to the total expansion the reservoir can muster on
its own, `Et = Eo + Efw` (oil-plus-dissolved-gas expansion **plus** the
rock-and-connate-water expansion).

Rearrange the MBE for a reservoir with **no gas cap and no water influx** and you
get `F = N * Et`, i.e. `F / Et = N`, a constant equal to the OOIP. That is the
Campbell / drive-diagnostic plot: chart `F / Et` against cumulative production
and *the shape of the curve names the drive*:

- **Flat** -> the reservoir is living off its own expansion alone:
  **depletion drive** (a.k.a. solution-gas / volumetric depletion above the
  bubble point). `F / Et` stays pinned at the OOIP.
- **Rising** -> an extra source of energy is pushing oil out beyond what
  expansion explains: **water drive** (an aquifer `We` is doing work the
  right-hand side does not account for, so the apparent `N` inflates over time).
- **Falling** -> a **gas cap** is expanding and its energy is being mis-charged
  to `Et`, dragging the apparent `N` down.

Well block **OD-014** on **OML 58** produced the history embedded in the starter.
It is a classic undersaturated block: pressure stays above the bubble point, so
`Bo` *increases* as pressure drops (the oil swells) and the free-gas term cancels
(`Rp - Rs = 0`), leaving `F = Np * Bo`.

Write one function:

- `diagnose(P, Np, Gp, Wp, Bo, Bg, Rs, Bw, Boi, Bgi, Rsi, Swi, cw, cf, Pi)`
  -> `(ratios_psi_free, label)` where:
  - `ratios` is the NumPy array of `F / Et` at every step **after** `t = 0`
    (skip the first row; at initial conditions `Et = 0` and the ratio is
    undefined).
  - `label` is a string: `"depletion"` if `F / Et` is essentially flat
    (coefficient of variation, `std / mean`, **below 0.02**), `"water drive"` if
    the ratio is clearly rising, or `"gas cap"` if it is clearly falling.

Use `calculate_mbe_terms(...)` (provided) to get `F`, `Eo`, `Efw`, then form
`Et = Eo + Efw`. Call `diagnose(...)` on the OD-014 inputs and store the result
in `ratios` and `label`.

For OD-014 you should find every `F / Et` value sitting right around
**50,000,000 STB** (the OOIP), a coefficient of variation well under 0.001, and
`label == "depletion"`. A **stable ratio means pure depletion**: the reservoir
is producing on its own expansion alone, with no aquifer and no gas cap feeding
it external energy. That is a sober diagnosis: depletion drive recovers the least
oil, so OD-014 is a candidate for pressure maintenance (water or gas injection)
if the economics support it.

# MBE Term Identification

The generalized **material balance equation (GMBE)** is a volume ledger: every
reservoir barrel that leaves the rock must be balanced by something expanding to
fill the void it left behind. Havlena and Odeh wrote it as

```
F = N * (Eo + m*Eg + Efw) + We
```

Before you can fit a straight line through it, you have to read each term and
know what physics it carries. This exercise is about *identifying* the terms,
not solving for OOIP; that comes next chapter-section.

Block **OD-014** on **OML 58** is a clean **undersaturated** oil reservoir: the
initial pressure (4,000 psi) sits well above the bubble point, and every step in
the production history stays above it. So solution gas never breaks out, the
solution GOR stays constant (`Rs == Rsi == 600 SCF/STB`), and the produced GOR
equals it (`Rp == Rs`). That single fact collapses most of the ledger.

## The four terms

For each pressure step the helper `calculate_mbe_terms(...)` returns:

- **`F` (underground withdrawal, RB).** The reservoir volume actually produced:
  `Np*(Bo + (Rp - Rs)*Bg) + Wp*Bw`. **Above the bubble point** `Rp - Rs == 0`
  and `Wp == 0`, so this simplifies to **`F = Np * Bo`**: the gas term cancels.
- **`Eo` (oil + dissolved-gas expansion, RB/STB).** `(Bo - Boi) + (Rsi - Rs)*Bg`.
  Above the bubble point `Rsi - Rs == 0`, so `Eo = Bo - Boi`. As pressure drops,
  the under-saturated oil **expands**, so `Bo` *rises* toward its bubble-point
  maximum and **`Eo` is strictly positive and increasing**. (This is the
  textbook trap: below the bubble point gas leaves solution and `Bo` falls, but
  we are *above* it, so `Bo` grows.)
- **`Efw` (rock + connate-water expansion, RB/STB).** `Boi*(cw*Swi + cf)*dP / (1 - Swi)`.
  As pressure drops, `dP = Pi - P` grows, the grains and the irreducible water
  expand into the pore space, and `Efw` grows with it; small but always
  positive in a depletion drive.
- **`Eg` (gas-cap expansion, RB/STB per unit `m`).** `Boi/Bgi * (Bg - Bgi)`.
  OD-014 has **no gas cap** (`m = 0`), so this term is multiplied out of the
  ledger; we still compute it for completeness.

With no aquifer and no gas cap, the ledger for OD-014 reduces to the
**depletion-drive** form `F = N * (Eo + Efw)`: pure expansion of oil, rock, and
connate water.

## Your job

Embed the dataset and the two helpers (already in `starter.py`), then write:

- `mbe_terms(...)`: call `calculate_mbe_terms(...)` with the OD-014 inputs and
  return a **dict** `{"F": F, "Eo": Eo, "Eg": Eg, "Efw": Efw}` (the four arrays,
  one value per pressure step).
- `dominant_drive_term(Eo, Efw)`: at the **last** pressure step (deepest
  drawdown), return the string `"Eo"` if oil expansion is the larger term, or
  `"Efw"` if rock + water expansion is larger. For an undersaturated oil the oil
  expansion dwarfs the rock/water term, so this should report `"Eo"`.

Store the dict in `terms` and the drive string in `drive`. You should find that
above the bubble point `F == Np*Bo` exactly, that `Eo[-1] > Eo[0]` and every
`Eo` is positive, that `Efw` climbs from 0 at the initial pressure, and that
oil expansion (`Eo`) is the dominant drive term at the last step.

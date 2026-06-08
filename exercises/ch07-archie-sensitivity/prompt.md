Water saturation from the Archie equation rides on four parameters: `a`,
`m`, `n`, and `Rw`. None of them are measured on the logging truck; they come
from core, from analogues, or from a regional default. So before you book a
barrel you should know **how much your answer moves when those numbers move.**

This is the OD-001 log over OML 58. The OIL PAY sand sits at **7400–7600 ft**.
You'll build effective porosity once, then run Archie three ways and compare
the average `Sw` in the pay zone.

Build the petrophysics chain on the full log:

- **Vshale** (linear): `IGR = (GR - gr_clean)/(gr_shale - gr_clean)`, clipped
  `0..1`, with `gr_clean = GR.quantile(0.05)` and `gr_shale = GR.quantile(0.95)`.
- **Density porosity**: `PHID = (2.65 - RHOB)/(2.65 - 1.0)`, clipped `0..0.45`.
- **Average / effective**: `PHIA = (PHID + NPHI)/2`,
  `PHIE = PHIA*(1 - Vsh)`, clipped `0..0.40`.

Then write two functions:

- `archie_sw(phie, rt, a, m, n, Rw)`, vectorized,
  `Sw = ((a*Rw)/(PHIE**m * RT))**(1/n)`, clipped `0..1`. Only trust it where
  `PHIE > 0.01`; elsewhere return `Sw = 1.0` (no porosity, no hydrocarbon).
- `pay_zone_mean_sw(logs, a, m, n, Rw)`: build `PHIE`, take the rows with
  `7400 <= DEPTH < 7600`, and return the **mean** `Sw` over the pay zone.

Run three cases on the pay zone and store each mean Sw:

1. **Base**: `a=0.81, m=2.0, n=2.0, Rw=0.04`
2. **Higher cementation**: `m=2.3` (others base)
3. **Higher water resistivity**: `Rw=0.08` (others base)

Put them in a dict `sens = {"base": ..., "high_m": ..., "high_rw": ...}`, and
set `moves_sw_most` to the string `"high_m"` or `"high_rw"`, whichever case
shifts Sw furthest from the base case. Both raising `m` and raising `Rw` make
the zone look *less* favourable (higher Sw); the question is which one your
reserve number is more exposed to.

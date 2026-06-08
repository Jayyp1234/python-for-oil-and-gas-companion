In the field you almost never get a tidy numpy array; you get a **LAS file**.
This one is **OD-007** on **OML 58**, four curves (`GR RT RHOB NPHI`) logged on
a 5-ft step. One `NPHI` sample in the upper shale is dead and was written as the
LAS null `-999.25`. The section is classic Niger-Delta stacking, top to bottom:
an upper shale, a wet sand, an oil-pay sand beneath it, and a lower shale.
Stacked deltaic bodies, each its own reservoir. Your job is to pick the one pay
sand out of that stack.

Write `evaluate_las(las_text)` that runs the **full base-case pipeline** on the
LAS and returns a summary dict:

1. Read the LAS with `lasio.read(io.StringIO(las_text))` and build `las.df()`
   (the `-999.25` null becomes `NaN` automatically; never hard-replace it).
2. **Vshale** (linear): `gr_clean` / `gr_shale` are the **5th / 95th percentiles**
   of `GR`; `IGR = (GR - gr_clean)/(gr_shale - gr_clean)`; `VSHALE = clip(IGR, 0, 1)`.
3. **Porosity**: `PHID = (2.65 - RHOB)/(2.65 - 1.0)` clipped 0..0.45;
   `PHIA = (PHID + NPHI)/2`; `PHIE = (PHIA * (1 - VSHALE))` clipped 0..0.40.
4. **Archie Sw** (base `a=0.81, m=2, n=2, Rw=0.04`):
   `SW = ((a*Rw)/(PHIE**m * RT))**(1/n)` clipped 0..1, only where `PHIE > 0.01`.
5. **Net pay** (base cutoffs): `VSHALE < 0.40` AND `PHIE > 0.08` AND `SW < 0.60`.
   `net_pay_ft = (passing samples) * step_ft`, where `step_ft` is the LAS depth
   step (here 5.0 ft).

Return `{well, n_curves, net_pay_ft, phie_pay, sw_pay}` where `well` is the LAS
well name, `n_curves` is how many log curves came in (excluding depth),
`net_pay_ft` is the pay footage, and `phie_pay` / `sw_pay` are the **mean PHIE**
and **mean SW over the net-pay samples only**.

The discipline: the dead `NPHI` sample must stay `NaN` so it can't sneak into a
pay count, and your endpoints come from the data, not a guess.

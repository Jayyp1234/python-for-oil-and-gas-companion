## Exercise 11.6: Fractional Flow Sensitivity
Plot the fractional flow curve for three different oil viscosities: 1 cp (light oil), 5 cp (medium), and 50 cp (heavy oil). How does the shock front saturation change? What does this mean for waterflood recovery efficiency in heavy oil reservoirs?

---

A waterflood on **OML 58** sweeps oil toward the producer only as fast as the
**fractional-flow curve** $f_w(S_w)$ allows. That curve (and therefore how much
oil you recover before water breaks through) is controlled by the **mobility
ratio**, here parameterised as the oil/water viscosity ratio
$M = \mu_o / \mu_w$. A favourable (low-$M$) flood pushes a piston-like front with
a high front saturation and clean sweep; an unfavourable (high-$M$) flood
fingers water through early, leaving oil behind.

You'll quantify this with the embedded `corey_relperm` and `fractional_flow`
helpers (do **not** re-derive them). Saturations live on a fixed grid
`SW = np.linspace(SWI, 1 - SOR, NPTS)` with `SWI = 0.2`, `SOR = 0.2`. Water
viscosity is held at `MU_W_CP = 0.5`; you vary the oil viscosity so that
`mu_o_cp = M * MU_W_CP`.

Your tasks:

1. Write `fw_curves(M_list)` returning a **dict** mapping each `M` in `M_list`
   to its fractional-flow array `fractional_flow(SW, SWI, SOR, M*MU_W_CP, MU_W_CP)`
   evaluated on the shared `SW` grid. Each value is a length-`NPTS` array.

2. Write `welge_front(Sw, fw, Swi)` returning the **Welge front saturation**
   `Sw_f`: the saturation on the grid that **maximises** the secant slope
   `fw / (Sw - Swi)` from the connate-water point. (The first grid point has
   `Sw == Swi`, so guard the division and ignore that point; return the `Sw`
   value at the arg-max as a `float`.)

3. Build `front_by_M`, a dict mapping each `M` in `M_LIST = [2, 10, 50]` to its
   front saturation `welge_front(SW, fw_curves(...)[M], SWI)`.

4. **Plot** all three `f_w(S_w)` curves on one axes (one `ax.plot` line per `M`),
   with an x-label, a y-label, a title, and a legend. Return the `Figure` as
   `fig`. The grader inspects the axes only, never pixels.

> **Think about it:** as $M$ climbs from 2 to 50 the front saturation $S_{w,f}$
> *drops* and the fractional flow at the front *falls*; water reaches the
> producer at a lower saturation, so less oil is displaced ahead of it. That is
> exactly why an unfavourable mobility ratio (heavy oil, hot water cut) wrecks
> waterflood sweep efficiency.

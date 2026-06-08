## Exercise 11.9: Corey Exponent Sensitivity
Using the Buckley-Leverett analysis, investigate how the Corey exponents ($n_o$ and $n_w$) affect the shape of the fractional flow curve and the shock front saturation. Test values from 1.5 to 4.0. What physical conditions lead to higher or lower Corey exponents?

---

Before a Buckley-Leverett study even starts, the **relative-permeability
curves** decide everything downstream: the fractional-flow shape, the shock
front, the sweep. The OML 58 reservoir team has good drainage `kro` data but is
unsure about the **water curvature**: the special-core-analysis lab fit the
water curve with a Corey exponent anywhere from `nw = 2` to `nw = 4`, and the
booking depends on which one you trust. A higher `nw` means water stays
*immobile longer* as the rock is flooded: sharper curvature, less water
relative permeability at any given saturation, which usually points to a more
water-wet, finer-pored rock.

You will quantify that water-curvature sensitivity directly off the Corey
model. The `corey_relperm` helper is embedded; do not re-derive it. The oil
exponent is held fixed at `no = 2.0`; only `nw` varies.

The endpoints are fixed for OML 58: connate water `SWI = 0.2`, residual oil
`SOR = 0.2`, `kro_max = 0.8`, `krw_max = 0.3`. The shared saturation grid `SW`
runs from `SWI` to `1 - SOR`.

Your tasks:

1. Write `kr_curves(nw_list)` returning a **dict** mapping each `nw` to a
   `(kro, krw)` tuple of numpy arrays evaluated on the shared `SW` grid with
   `no=2.0` fixed:
   `corey_relperm(SW, SWI, SOR, kro_max=KRO_MAX, krw_max=KRW_MAX, no=2.0, nw=nw)`.

2. Call `kr_curves([2, 3, 4])` and store it in `curves_by_nw`.

3. Write `plot_kr_families(nw_list)` that draws, on one axes, the `kro(Sw)` and
   `krw(Sw)` lines for **every** `nw` in `nw_list` (so at least
   `2 * len(nw_list)` lines), with an x-label, a y-label, a title, and a legend.
   Return the `Figure`.

The grader checks the physics, not the styling: at any interior `Sw` a **higher
`nw` gives a lower `krw`** (sharper curvature); the endpoints `krw(SWI) = 0` and
`kro(1 - SOR) = 0` must hold exactly; and it recomputes `krw` at one saturation
for one `nw` from the Corey definition. It also confirms `krw` reaches its
endpoint `KRW_MAX` at `Sw = 1 - SOR` for every `nw`.

> **Think about it:** every `krw` curve passes through the *same* two
> endpoints: `krw = 0` at `SWI` and `krw = KRW_MAX` at `1 - SOR`. The exponent
> only bends the curve *between* them. Why does a sharper (higher-`nw`) water
> curve usually delay water breakthrough and improve sweep?

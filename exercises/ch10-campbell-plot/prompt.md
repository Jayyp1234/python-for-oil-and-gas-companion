## Exercise 10.8: Campbell Plot
A Campbell plot graphs $F/E_t$ vs. cumulative production $N_p$. If OOIP is correct, the plot should be flat (horizontal). A rising trend suggests water influx or gas cap expansion not accounted for. Generate the Campbell plot for the data in this chapter. Is the interpretation consistent with the Havlena-Odeh plot?

---

The **Campbell plot** is the material-balance engineer's lie detector. It graphs
the underground withdrawal divided by the total expansion, `F / Et`, against
cumulative oil produced `Np`. The whole trick rests on the general MBE for a
reservoir with no gas cap and no aquifer:

```
F = N * Et        where   Et = Eo + Efw
```

If your **OOIP** `N` is right and the only energy in the tank is fluid and rock
expansion (pure **depletion drive**), then `F / Et` must equal `N` at every
pressure step: a dead-**flat** horizontal line. The plot is reading `N` off the
y-axis for you.

A **rising** `F / Et` trend is the tell-tale of energy you have not modelled:
water encroaching from an aquifer (`We`) or a gas cap expanding both add to `F`
without showing up in `Et`, so the ratio climbs as `Np` grows. The Campbell plot
turns "is my OOIP and drive assumption consistent?" into "is this line flat?"

Reservoir **Otumara-4** on **OML 58** is undersaturated (pressure above the
bubble point). Six pressure surveys are tabulated in `starter.py`. The
`calculate_mbe_terms(...)` helper returns `F`, `Eo`, `Efw` (and more); copy it
verbatim.

Write **`campbell(P, Np, Gp, Wp, Bo, Bg, Rs, Bw, Boi, Bgi, Rsi, Swi, cw, cf, Pi)`**
that:

1. calls `calculate_mbe_terms(...)` to get `F`, `Eo`, `Efw`,
2. forms `Et = Eo + Efw`,
3. **drops the first survey** (`t = 0`, where `F = 0` and `Et = 0`, so `F/Et` is
   undefined),
4. returns a tuple `(np_array, f_over_et_array)`: the producing `Np` values and
   the matching `F / Et` ratios.

Then build a matplotlib figure that plots `f_over_et` vs `np_array` (a scatter
or line) **plus a horizontal reference line** drawn at the mean of `f_over_et`
(use `ax.axhline(...)`), so a flat profile sits right on the reference.

Call `campbell(...)` on the Otumara-4 data and store the results in `np_array`
and `f_over_et`. You should find `F / Et` essentially constant at about
**50,000,000 STB**; its spread (max minus min) is well under 1% of the mean.
Flat line, one OOIP, no surprises: **Otumara-4 is on depletion drive and the
volumetric OOIP is consistent.** If this line had ramped upward across `Np`,
you would go hunting for the aquifer you forgot to put in the model.

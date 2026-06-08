Archie's equation is the field standard for water saturation, but it assumes
**clean** sand: it treats shale-bound water as if it were nothing. In a shaly
sand the clay carries its own conductivity, which Archie blames on extra
formation water, so Archie reads **optimistically high** Sw and can bury a
pay zone under a fake "wet" reading.

The **Simandoux** equation adds the shale conductivity term:

$$\frac{1}{R_t} = \frac{\phi_e^{\,m}\,S_w^{2}}{a\,R_w} + \frac{V_{sh}\,S_w}{R_{sh}}$$

For `n = 2` this is **quadratic in Sw**. Write `A = phie**m / (a*Rw)` and
`B = vsh / Rsh`; then `A·Sw² + B·Sw − 1/Rt = 0`, whose physical root is

$$S_w = \frac{-B + \sqrt{B^2 + 4A/R_t}}{2A}$$

You are evaluating the OIL PAY sand in **OD-007 (OML 58)**. This particular sand
is fairly clean, so Archie and Simandoux nearly agree on it; but the moment a
sand carries real dispersed clay the gap opens fast, and that is exactly where
Simandoux earns its keep. Implement both and measure the gap.

Implement three functions:

1. `archie_sw(phie, rt, a, m, Rw)`: standard Archie with `n = 2`:
   `Sw = sqrt((a*Rw) / (phie**m * rt))`, clipped to `0..1`. Vectorized over
   numpy arrays.
2. `simandoux_sw(phie, rt, vsh, a, m, Rw, Rsh)`: the quadratic root above,
   clipped to `0..1`. Vectorized.
3. `pay_zone(logs, gr_clean, gr_shale, a, m, Rw, Rsh)`: over the OIL PAY
   sand (DEPTH in `[7400, 7600)`) compute `Vsh` (linear), `PHIE`, then both
   saturations, and return a dict with `sw_archie_mean`, `sw_simandoux_mean`,
   `vsh_mean`, and `sw_uplift` (= `sw_archie_mean − sw_simandoux_mean`).

The endpoints, porosity recipe, and parameters are defined for you in the
starter. Simandoux always lands at or below Archie: the gap *is* the shale
conductivity Archie ignores. In a clean sand it's a fraction of a saturation
unit; in a shaly sand (`Vsh ≈ 0.3`) it can be 10+ saturation units. The
difference between booking the sand and walking away from it.

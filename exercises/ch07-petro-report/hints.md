# Hints

## Hint 1

This is the whole chapter in one function. There are no new equations, only
assembly. Run the pipeline once on `logs`, build a boolean net-pay mask, then
read every reported number off the same arrays. Take the GR endpoints from
`logs["GR"].quantile(0.05)` and `0.95`; those are both your `gr_endpoints` and
the denominators of the linear-Vshale IGR.

## Hint 2

Compute `vsh`, `phie`, and `sw` exactly as in the earlier exercises (density
porosity with `RHO_MATRIX=2.65` / `RHO_FLUID=1.0`, `PHIE = PHIA*(1 - vsh)`
clipped 0..0.40, Archie `SW = ((A*RW)/(PHIE**M * RT))**(1/N)` only where
`PHIE > 0.01`). The net-pay mask is `(vsh < 0.40) & (phie > 0.08) & (sw < 0.60)`,
so `net_pay_ft = int(mask.sum()) * STEP_FT`. The pay-zone means are
`phie[mask].mean()` and `sw[mask].mean()`.

## Hint 3

Gross is the full logged interval: `(DEPTH.max() - DEPTH.min()) + STEP_FT`
(850 ft here), so `n2g = net_pay_ft / gross_ft`. Then
`pay_hpt = net_pay_ft * pay_phie * (1 - pay_sw)`. For the flag:
`good` if `pay_phie > 0.15 and pay_sw < 0.35`; `poor` if `pay_phie < 0.08 or
pay_sw > 0.60`; else `moderate`. Return everything in a dict with the exact
keys from the prompt: `depth_range` and `gr_endpoints` are tuples.

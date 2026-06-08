# Hints

## Hint 1

Archie with `n = 2` is just `Sw = sqrt((a*Rw) / (phie**m * rt))`. Keep
everything as numpy arrays so the formula runs element-wise, then
`np.clip(sw, 0.0, 1.0)` so a low-porosity, low-Rt sample can't report more
than 100% water.

## Hint 2

Simandoux is the same physics plus a shale term. Build the two coefficients
first: `A = phie**m / (a*Rw)` and `B = vsh / Rsh`. Then you are solving
`A*Sw**2 + B*Sw - 1/rt = 0`. Take the **positive** quadratic root,
`(-B + np.sqrt(B**2 + 4*A/rt)) / (2*A)`, and clip `0..1`. When `vsh` is 0,
`B` is 0 and this collapses straight back to the Archie expression.

## Hint 3

For `pay_zone`, slice the OIL PAY sand with
`logs[(logs["DEPTH"] >= 7400.0) & (logs["DEPTH"] < 7600.0)]`. Compute `vsh`
with the linear index, `phie` with the supplied porosity helper, pull `rt`,
then call both `archie_sw` and `simandoux_sw`. Return the means plus
`sw_uplift = sw_archie_mean - sw_simandoux_mean`; because the shale term only
ever lowers Sw, that uplift comes out positive on a shaly sand.

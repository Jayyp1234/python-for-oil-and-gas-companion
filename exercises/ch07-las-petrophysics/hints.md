# Hints

## Hint 1

`las = lasio.read(io.StringIO(las_text))` then `df = las.df()` gives you a
depth-indexed frame with the `-999.25` null already turned into `NaN`; don't
touch it. The well name lives in `las.well["WELL"].value`, and the number of log
curves is just `df.shape[1]`.

## Hint 2

Build the columns in order. `gr_clean`/`gr_shale` are `df["GR"].quantile(0.05)`
and `.quantile(0.95)`; `VSHALE = ((df["GR"] - gr_clean)/(gr_shale - gr_clean)).clip(0, 1)`.
Then `PHID = ((2.65 - df["RHOB"])/(2.65 - 1.0)).clip(0, 0.45)`,
`PHIE = (((PHID + df["NPHI"])/2) * (1 - VSHALE)).clip(0, 0.40)`, and Archie
`SW = ((0.81*0.04)/(PHIE**2 * df["RT"]))**0.5`, clipped 0..1, set to 1 where
`PHIE <= 0.01`.

## Hint 3

The pay mask is `(VSHALE < 0.40) & (PHIE > 0.08) & (SW < 0.60)`. Any row with a
`NaN` (the dead `NPHI`) makes the comparison `False`, so it drops out for free.
That's the whole point of leaving the null as `NaN`. Then
`net_pay_ft = int(pay.sum()) * STEP_FT`, and the pay averages are
`float(phie_frac[pay].mean())` and `float(sw_frac[pay].mean())`. Return the dict
with keys `well, n_curves, net_pay_ft, phie_pay, sw_pay`.

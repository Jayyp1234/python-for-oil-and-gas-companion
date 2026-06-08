# Hints

## Hint 1

Start with the OOIP formula straight from the prompt. The constant 7758 turns
acre-feet of pore volume into barrels, `phi * (1 - sw)` is the fraction of rock
that is oil-filled pore space, and dividing by `bo` converts reservoir barrels
to stock-tank barrels:
`return 7758 * area_acres * h_ft * phi * (1 - sw) / bo`. For OD-009 that lands on
4,189,320 STB.

## Hint 2

`volumetric_eur` is just the recovery-factor multiply: `return ooip * rf`. With
`ooip = 4,189,320` and `rf = 0.15` you get 628,398 STB. Keep the two functions
separate; `reconcile` will call both, and the hidden tests call each one on
fresh inputs.

## Hint 3

In `reconcile`, compute `ooip = volumetric_ooip(...)`, then
`eur_vol = volumetric_eur(ooip, rf)`, then `ratio = dca_eur_bbl / eur_vol`
(DCA over volumetric, so a value below 1 means DCA is the more conservative
number). Return `{"ooip": ..., "eur_vol": ..., "eur_dca": float(dca_eur_bbl),
"ratio": ...}` and finally set
`report = reconcile(AREA_ACRES, H_FT, PHI, SW, BO, RF, DCA_EUR_BBL)`.

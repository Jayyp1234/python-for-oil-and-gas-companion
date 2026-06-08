# Hints

## Hint 1

You do not have to derive `F`, `Eo`, or `Efw` by hand; call the provided
`calculate_mbe_terms(...)` with the OD-014 inputs and unpack what you need:
`F, Eo, _Eg, Efw, _Rp, _dP = calculate_mbe_terms(...)`. Then the total expansion
the reservoir can supply on its own is simply `Et = Eo + Efw`.

## Hint 2

At `t = 0` the reservoir is at initial conditions, so `Et = 0` and `F / Et` is
undefined (a divide-by-zero). Form the full ratio array and then **drop the first
row**: `ratios = (F / Et)[1:]`. For OD-014 every surviving value lands right
around 50,000,000 STB. That flat level *is* the OOIP, because the rearranged MBE
with no gas cap and no aquifer says `F / Et = N`.

## Hint 3

Diagnose the shape with the coefficient of variation, `cov = ratios.std() /
ratios.mean()`. If `cov < 0.02` the line is flat -> `label = "depletion"`.
Otherwise compare the ends: `ratios[-1] > ratios[0]` means it is climbing ->
`"water drive"` (an aquifer is adding energy the right-hand side does not model);
a falling line means `"gas cap"`. Return `(ratios, label)`, then set
`ratios, label = diagnose(P_psi, Np_stb, Gp_scf, Wp_stb, Bo, Bg, Rs, Bw, Boi,
Bgi, Rsi, Swi, cw, cf, Pi)`.

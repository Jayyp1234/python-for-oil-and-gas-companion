# Hints

## Hint 1

Lean on the helpers; you do not re-derive the physics. Call
`calculate_mbe_terms(P_psi, Np_stb, Gp_scf, Wp_stb, Bo, Bg, Rs, Bw, Boi, Bgi,
Rsi, Swi, cw, cf, Pi)` to get `F, Eo, Eg, Efw, Rp, dP`, then form the
Havlena-Odeh abscissa `x = Eo + Efw`. The whole study is just reading numbers off
that one straight line.

## Hint 2

Fit OOIP with `ooip_through_origin(x[1:], F[1:])`. The `[1:]` drops the t = 0 row,
which sits exactly on the origin and would otherwise distort the slope. The slope
it returns **is** `ooip_stb`; the second value is your `r2`. On the D-Block this
lands on 50,000,000 STB with R² above 0.999, because an undersaturated reservoir
with no gas cap and no aquifer plots as an almost perfect line.

## Hint 3

Diagnose the drive from the plot `y = F[1:] / x[1:]`. For pure depletion every
`y` equals `N`, so the line is flat. Check `y[-1] / y[0]`: within a few percent
of 1 (say `<= 1.03`) -> `'depletion'`; a strong rise (`> 1.15`) -> `'water drive'`;
in between -> `'gas cap'`. Then `rf = Np_stb[-1] / ooip_stb` and
`withdrawal_rb = float(F[-1])`. Return
`{"ooip_stb": float(ooip_stb), "r2": float(r2), "drive": drive, "rf": float(rf),
"withdrawal_rb": float(withdrawal_rb)}` and set
`study = material_balance_study(...)`.

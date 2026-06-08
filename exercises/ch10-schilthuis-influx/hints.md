# Hints

## Hint 1

`cumulative_we` is a running total of the influx rate. Each year the aquifer
pushes in `k * (Pi - P)` reservoir barrels, and the *cumulative* influx is the
sum of all the years up to now. NumPy gives you the running sum directly:
`drawdown = Pi - np.asarray(P_psi, float)` then `return k * np.cumsum(drawdown * dt)`.
At the first step `P == Pi`, so the drawdown is zero and `We[0]` comes out 0.

## Hint 2

For `ooip_with_influx`, remember the Havlena-Odeh idea: OOIP is the slope of
the underground withdrawal against the expansion. The only change is that the
aquifer already supplied `We`, so the rock+oil expansion only has to account for
`F - We`. Build `x = (Eo + Efw)[1:]` and `f_corr = (F - We)[1:]` (drop the `t=0`
row, where every term is zero), then call `ooip_through_origin(x, f_corr)` and
return its first element (the slope `N`).

## Hint 3

Wire it together at module level:
`we_rb = cumulative_we(P_psi, Pi, K_RB_PSI_YR)`,
`ooip_no_influx_stb = ooip_through_origin((Eo + Efw)[1:], F[1:])[0]`, and
`ooip_with_influx_stb = ooip_with_influx(F, Eo, Efw, we_rb)`. The no-influx slope
lands near 50 MMSTB; once you subtract a positive, growing `We` the corrected
slope drops to about 34.9 MMSTB. If your "with influx" number is *larger* than
the no-influx one, you probably added `We` instead of subtracting it.

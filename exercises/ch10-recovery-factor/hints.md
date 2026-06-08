# Hints

## Hint 1

`recovery_factor` is the simplest function in the chapter: just the ratio of
what you have produced to what was there to begin with:
`return np_stb / ooip_stb`. Keep it a plain divide with no rounding or clamping;
the hidden tests feed it fresh pairs of numbers and check the exact quotient.

## Hint 2

For `estimate_ooip`, reuse the two helpers that are already defined. Call
`calculate_mbe_terms(P_psi, Np_stb, Gp_scf, Wp_stb, Bo, Bg, Rs, Bw, Boi, Bgi,
Rsi, Swi, cw, cf, Pi)` to get `F, Eo, Eg, Efw, Rp, dP`, then build the
Havlena-Odeh abscissa `x = Eo + Efw`. The first survey point is at `t = 0`, where
both `F` and `x` are zero, so slice it off with `ooip_through_origin(x[1:], F[1:])`
and return the `N` it gives you (~50,000,000 STB).

## Hint 3

Wire the pieces together at module level: `ooip_stb = estimate_ooip()`,
`np_last_stb = float(Np_stb[-1])` (the most recent cumulative production,
954,191 STB), and `rf_now = recovery_factor(np_last_stb, ooip_stb)`. That lands
near `0.019`, under 2% recovered. Against the depletion-drive ultimate band of
5 – 20%, this block has a long runway left, which is exactly the read a reserves
committee wants from a single recovery-factor number.

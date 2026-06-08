# Hints

## Hint 1

`below_pb_terms` is a thin wrapper. Call the provided `calculate_mbe_terms` with
your eight arguments **plus** the module-level initial properties
(`Boi, Bgi, Rsi, Swi, cw, cf, Pi`), then return only the first two of its six
outputs: `F` and `Eo`. Something like
`F, Eo, Eg, Efw, Rp, dP = calculate_mbe_terms(P, Np, Gp, Wp, Bo, Bg, Rs, Bw, Boi, Bgi, Rsi, Swi, cw, cf, Pi)`
followed by `return F, Eo`. `naive_F` is just `Np * Bo`.

## Hint 2

The whole point is the gas term. Inside `calculate_mbe_terms`, `Rp = Gp / Np`,
so with `Gp = Rp * Np` the produced GOR comes back out as `Rp`. At the bubble
point `Rp = Rs = 600`, so `(Rp - Rs)*Bg = 0` and `F` collapses to `Np*Bo`, the
naive value. Below `Pb`, `Rp > Rs`, the term is positive, and the gap
`F_full - F_naive = Np*(Rp - Rs)*Bg` opens up (171,600 RB at 2,600 psi;
540,000 RB at 2,400 psi).

## Hint 3

Wire the three results in order: `F_full, Eo = below_pb_terms(P_psi, Np_stb,
Gp_scf, Wp_stb, Bo, Bg, Rs, Bw)`, then `F_naive = naive_F(Np_stb, Bo)`, then
`F_gap = F_full - F_naive`. `Eo = (Bo - Boi) + (Rsi - Rs)*Bg`; at 2,400 psi that
is `(1.290 - 1.310) + (600 - 480)*0.00150 = -0.020 + 0.180 = 0.160`, the
shrinkage is more than offset by the liberated-gas term, so `Eo` stays positive
and rises. Keep `Gp_scf = Rp_gor * Np_stb` exactly as defined; if you pass a
wrong `Gp`, the recomputed `Rp` inside the engine will be off and the gap checks
will fail.

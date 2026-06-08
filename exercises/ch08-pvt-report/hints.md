# Hints

## Hint 1

Compute the things that don't change first, outside the loop:
`gamma_o = api_to_sg(API)`, `mu_od = beggs_robinson_dead_oil(T_F, API)`, and
the bubble point `pb_psia = standing_bubble_point(Rs_at_Pb, gamma_g, T_F, API)`.
For the base fluid `pb_psia` lands near 2525 psia, and that single number decides
every row's `state`.

## Hint 2

Loop over `pressures` and branch on `P >= pb_psia`. When it's true the oil is
`'undersaturated'` and all the gas is still in solution, so
`rs_scf_stb = Rs_at_Pb` (a constant). When it's false the oil is `'saturated'`
and gas has broken out, so `rs_scf_stb = vasquez_beggs_Rs(P, T_F, API, gamma_g)`,
which is smaller. Compute `Rs` first; both `Bo` and `mu` depend on it.

## Hint 3

With `rs_scf_stb` in hand: `bo_rb_stb = standing_Bo(rs_scf_stb, gamma_g,
gamma_o, T_F)` and `mu_cp = beggs_robinson_live_oil(mu_od, rs_scf_stb)`. Append
`{"p_psia": float(P), "rs_scf_stb": ..., "bo_rb_stb": ..., "mu_cp": ...,
"state": ...}` to a list and return it: one dict per pressure, in the same
order as the input. Finally set
`report = pvt_report(BASE_API, BASE_GAMMA_G, BASE_T_F, BASE_RS_AT_PB, PRESSURES)`.

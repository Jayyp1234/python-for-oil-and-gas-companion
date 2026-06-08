# Hints

## Hint 1

This is a wiring exercise, not a derivation; every number comes from a
correlation that is already defined for you. Inside `characterize`, call the
helpers in order and collect their outputs into a dict. Compute `gamma_o`
first with `api_to_sg(API)`, because both `standing_Bo` and the rest of the
report lean on it.

## Hint 2

`standing_Bo` wants the **oil specific gravity**, not the API number, so pass
the `gamma_o` you just computed. For viscosity you need two steps: get the
dead-oil viscosity from `beggs_robinson_dead_oil(T_F, API)`, then feed that
into `beggs_robinson_live_oil(mu_od, Rs)` to fold in the gas in solution. The
live value will be noticeably lower; dissolved gas thins the oil.

## Hint 3

The reservoir state is one comparison: `state = "undersaturated" if Pi >
pb_psia else "saturated"`, and `undersaturation_psi = Pi - pb_psia`. Return a
dict with exactly these keys: `gamma_o`, `pb_psia`, `bo_at_pb`, `mu_at_pb`,
`state`, `undersaturation_psi`. Then call it on the discovery data,
`report = characterize(API, GAMMA_G, T_F, PI_PSIA, RS_SCF_STB)`, and set
`discovery_state = report["state"]`. With Pb near 2330 psia and Pi at 4800,
this discovery is undersaturated.

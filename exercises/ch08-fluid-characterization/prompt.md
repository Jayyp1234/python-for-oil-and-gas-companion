A wireline crew has just logged a new discovery on OML 58 and the lab
turned around a separator test overnight. Before anyone books a barrel or
sizes a facility, the reservoir engineer runs **one** calculation: a fluid
characterization that tells you what kind of oil you have and (critically)
whether the reservoir sits **above or below its bubble point**. That single
fact decides everything downstream: whether free gas is coming out of
solution in the reservoir, how you model the OOIP, and how the well will
behave on first draw-down.

This is the discovery summary. You are given the cards on the table:

- **API gravity**: 29° (a medium crude)
- **Gas specific gravity** `gamma_g`: 0.82
- **Reservoir temperature** `T_F`: 195 °F
- **Initial reservoir pressure** `Pi`: 4800 psia
- **Initial solution GOR** `Rs`: 480 scf/STB

Write **one** function that bundles the whole characterization:

```python
characterize(API, gamma_g, T_F, Pi, Rs) -> dict
```

It must return a dict with exactly these keys:

- `gamma_o`: oil specific gravity from `api_to_sg(API)`.
- `pb_psia`: bubble-point pressure from `standing_bubble_point(Rs, gamma_g, T_F, API)`.
- `bo_at_pb`: oil FVF at the bubble point, `standing_Bo(Rs, gamma_g, gamma_o, T_F)`
  (Standing's `Bo` is evaluated at bubble-point conditions; it uses the
  oil gravity you just computed, not the API).
- `mu_at_pb`: live-oil viscosity at the bubble point: take the dead-oil
  viscosity `beggs_robinson_dead_oil(T_F, API)`, then apply the gas-in-solution
  correction `beggs_robinson_live_oil(mu_od, Rs)`.
- `state`: the string `"undersaturated"` if `Pi > pb_psia`, else `"saturated"`.
- `undersaturation_psi`: the cushion `Pi - pb_psia` (how far the reservoir
  sits above its bubble point).

Then call `characterize` on the discovery data above and store the result in
`report`, and pull `state` out into `discovery_state` for a quick read.

For this fluid the bubble point lands well below 4800 psia, so the reservoir
is **undersaturated**: no free gas in the reservoir yet, and that
`undersaturation_psi` cushion is the pressure you can produce before gas
starts breaking out.

## Exercise 8.7: Build a PVT Report

Write a function `pvt_report(API, gamma_g, T_F, Rs_at_Pb, pressures)` that generates a complete PVT property table showing Rs, Bo, μo, and fluid state (undersaturated/saturated) at each pressure in the input list.

Format the output as a report-ready table with headers and units. Test it with at least two different fluids.

---

This is the capstone for the PVT chapter: one function that turns four
fluid parameters and a pressure schedule into a reservoir-engineering
**PVT report**: exactly the table you would hand a material-balance or
nodal-analysis run.

The base fluid is the **OML 58** black oil: `API = 32`, `gamma_g = 0.75`,
`T_F = 185`, with `Rs_at_Pb = 550 scf/STB`. Its bubble point lands near
**2525 psia** (Standing). Above that pressure the oil is *undersaturated*;
all the gas is dissolved and `Rs` is pinned at `Rs_at_Pb`. Below it the oil
is *saturated*: free gas has broken out and the dissolved `Rs` falls with
pressure.

Write `pvt_report(API, gamma_g, T_F, Rs_at_Pb, pressures)` returning a
**list of dicts**, one per pressure (same order as `pressures`), each with:

| key            | meaning                                                |
|----------------|--------------------------------------------------------|
| `p_psia`       | the pressure (float)                                   |
| `rs_scf_stb`   | solution GOR at that pressure                          |
| `bo_rb_stb`    | oil formation volume factor (`standing_Bo`)            |
| `mu_cp`        | live-oil viscosity (Beggs-Robinson)                    |
| `state`        | `'undersaturated'` if `P >= Pb` else `'saturated'`     |

Rules at each pressure `P`:

- Compute the bubble point once with `standing_bubble_point(Rs_at_Pb, ...)`.
- If `P >= Pb`: `state = 'undersaturated'`, `rs_scf_stb = Rs_at_Pb`
  (constant; gas stays in solution).
- If `P <  Pb`: `state = 'saturated'`,
  `rs_scf_stb = vasquez_beggs_Rs(P, T_F, API, gamma_g)` (gas comes out of
  solution as pressure drops).
- `bo_rb_stb = standing_Bo(rs_scf_stb, gamma_g, gamma_o, T_F)` where
  `gamma_o = api_to_sg(API)`.
- `mu_cp = beggs_robinson_live_oil(mu_od, rs_scf_stb)` where
  `mu_od = beggs_robinson_dead_oil(T_F, API)` is the dead-oil viscosity.

Then build the report for the base fluid over the `PRESSURES` schedule
already defined for you (it straddles the bubble point) and store it in
`report`.

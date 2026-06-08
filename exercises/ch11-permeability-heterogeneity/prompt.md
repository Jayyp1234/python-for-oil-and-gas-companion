## Exercise 11.2: Permeability Heterogeneity
Modify the simulator to use a non-uniform permeability field: cells 1–25 have k=200 md, cells 26–50 have k=20 md. Run the simulation and compare the pressure profile to the uniform case. Where does pressure drop most steeply and why?

---

Real reservoirs are never a single uniform sand. The **OML 58** flow unit you are
modelling is a 5,000-ft-long, 200 md sand, except for a **tight, low-permeability
streak** (a cemented or shaly interval) of just **10 md** sitting in the middle of
the grid. Flow has to squeeze through that streak, and Darcy's law guarantees the
consequence: where transmissibility collapses, the **pressure gradient must spike**
to keep the same flux moving. That localized pressure drop is exactly what a
simulator captures and a hand-drawn straight-line gradient never would.

The setup is a steady-throughflow line drive: a constant-rate water **injector** at
cell 0 pushes fluid toward a constant-**BHP producer** at the last cell, so a stable
pressure gradient develops across the whole grid. You will build the non-uniform
permeability field, run the simulator, and prove the streak throttles the flow.

The verified `Reservoir1D` simulator (harmonic-mean transmissibility, real
cross-section, Peaceman wells) and all reservoir constants are embedded. **Do not
re-derive or edit them.**

Your tasks:

1. Write `build_k()` returning a length-`NX` float array: every cell is `K_SAND`
   (200 md) **except** the streak cells `STREAK_START:STREAK_END`
   (cells 20–24, five cells), which are `K_STREAK` (10 md). This is the
   heterogeneous permeability field.

2. Write `run_hetero(k_array)`:
   - construct `Reservoir1D(NX, LENGTH_FT, WIDTH_FT, HEIGHT_FT, k_array, PHI, CT_PSI,
     MU_CP, PI_PSI, Bo=BO)`,
   - add a constant-rate injector at cell 0: `add_well(0, rate_stbd=INJ_RATE_STBD)`,
   - add a constant-BHP producer at the last cell:
     `add_well(NX - 1, bhp_psi=PROD_BHP_PSI)`,
   - `run(DAYS, DT_DAYS)` and **return the final pressure array** `res.P` (psi).

3. Write `dp_across(p_psi, i0, i1)` returning the absolute pressure drop
   `abs(p_psi[i1] - p_psi[i0])` between two cell indices.

4. Write `harmonic_T(k_array, i, j)` returning the harmonic-mean **transmissibility**
   at the boundary between adjacent cells `i` and `j`, recomputed from scratch:
   $$k_h = \frac{2\,k_i\,k_j}{k_i + k_j}, \qquad
     T = \frac{\beta\,k_h\,A}{\mu\,B_o\,\Delta x}$$
   with `BETA = 1.127e-3`, area `A = WIDTH_FT * HEIGHT_FT`, and
   `dx = LENGTH_FT / NX`. (This is the same `_T` the simulator uses internally;
   you are confirming you understand where the throttling comes from.)

5. Run it: build `k_field = build_k()`, `p_final = run_hetero(k_field)`, then store
   the drop across the streak as `dp_streak_psi = dp_across(p_final, STREAK_START,
   STREAK_END)` and the drop across an **equal five-cell span of clean sand** as
   `dp_sand_psi = dp_across(p_final, SAND_LO, SAND_HI)`.

> **Think about it:** the streak's boundary transmissibility is the *harmonic* mean
> of 200 md and 10 md (about **19 md**, barely above the low value, not the average
> of ~105 md. A series of resistances is dominated by the worst one. That is why a
> thin tight streak can drop more pressure than the entire rest of the reservoir
> combined, and why upscaling permeability with an arithmetic average badly
> over-predicts deliverability through layered or baffled rock.

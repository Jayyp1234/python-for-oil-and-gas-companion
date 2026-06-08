## Exercise 11.8: Boundary Conditions
The simulator uses no-flow boundaries by default (no flux at x=0 and x=L). Modify it to support a constant-pressure boundary at x=L (representing an aquifer). How does this change the pressure profile and the well's production rate over time?

---

The 1D simulator embedded below is **sealed**: it has no-flow boundaries at both
ends (`x=0` and `x=L`), so the only thing that moves fluid is a well. On block
**OML 58** we have producer **OD-021** sitting at the heel (`cell 0`), pulling a
steady `q_stbd = -100` STB/d. With both ends sealed, the only energy available is
the rock-and-fluid expansion of a finite, closed tank; the reservoir simply
*depletes*.

Real reservoirs are rarely sealed. A water-bearing **aquifer** downdip acts like
an effectively infinite tank held at the initial pressure $P_i$: as the reservoir
draws down, the aquifer feeds water across the boundary and **supports** the
pressure. The cheap, standard way to bolt an aquifer onto a finite-difference
model is to place a **high-productivity BHP well in the last cell, pinned to
$P_i$**. That cell can take or give as much fluid as needed to stay at $P_i$,
which is exactly a constant-pressure (Dirichlet) boundary at `x=L`.

The simulator (`Reservoir1D`, with `add_well(cell, rate_stbd=.., bhp_psi=..,
rw_ft=.., skin=..)`) is embedded; do **not** re-derive it. The reservoir is set
up for you (`make_reservoir()` returns a fresh, identical `Reservoir1D` each
call). Your job is the boundary condition.

Your tasks:

1. Write `run_bc(aquifer: bool, days=720.0, dt_days=10.0) -> (Pavg_psi, Pbnd_psi)`.
   - Start from `sim = make_reservoir()`.
   - Always add the producer: `sim.add_well(cell=0, rate_stbd=Q_PROD_STBD)`
     (`Q_PROD_STBD = -100.0`).
   - **If `aquifer` is True**, add the constant-pressure boundary: a BHP well in
     the **last** cell (`sim.nx - 1`) pinned to `bhp_psi = sim.Pi`, using
     `rw_ft = AQ_RW_FT` and `skin = AQ_SKIN` (a near-wellbore radius gives this
     well a large Peaceman index, so the cell is clamped to $P_i$). If `aquifer`
     is False, add **no** boundary well: the model stays sealed.
   - Run with `sim.run(days, dt_days)`.
   - Return a tuple `(float(sim.P.mean()), float(sim.P[-1]))`: the final average
     reservoir pressure and the pressure in the last (boundary) cell, both in psi.

2. Call `run_bc(False)` and store it in `sealed` (a `(Pavg, Pbnd)` tuple).
   Call `run_bc(True)` and store it in `supported`.

> **Think about it:** with the aquifer the reservoir should deplete **less**.
> `supported`'s final $P_{avg}$ must be *higher* than `sealed`'s, and the
> boundary cell should sit right at $P_i$ (≈ 4000 psi) because the aquifer holds
> it there. The sealed case has nowhere to draw energy from, so it bleeds down
> hard. This single line (aquifer or no aquifer) is often the difference
> between a field that needs water injection on day one and one that flows on its
> own for years.

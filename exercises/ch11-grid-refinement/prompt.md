## Exercise 11.1: Grid Refinement Study
Run the 1D simulator from this chapter with 10, 25, 50, 100, and 200 grid cells. Plot the pressure profile at t=180 days for each case. At what grid resolution does the solution stop changing significantly? Why does this matter for practical simulation work?

---

A reservoir model has **no "correct" number of grid cells**. Coarse grids run
fast but smear the answer; fine grids are accurate but slow. The only honest way
to pick a grid is a **refinement study**: run the *same* problem at increasing
resolution and watch the answer settle. When refining the grid further stops
moving the result by much, the solution has **converged** and the coarsest grid
that is "close enough" is the one you ship.

You will run a depletion case on **OML-58**: a 2000-ft × 1000-ft × 100-ft sand
(`k = 100 md`, `phi = 0.2`, `ct = 1.5e-5 /psi`, `mu = 2 cp`, `Pi = 4000 psi`,
`Bo = 1.2`) with a single producer at cell 0 held on **constant BHP of 2500 psi**.
Each run advances `180 days` with `dt = 1 day`. The `Reservoir1D` simulator is
embedded; do **not** re-derive it.

Your tasks:

1. Write `metric_for_nx(nx)`.
   - Build `Reservoir1D(nx, length_ft=LENGTH_FT, width_ft=WIDTH_FT,
     height_ft=HEIGHT_FT, k_md=K_MD, phi=PHI, ct_psi=CT_PSI, mu_cp=MU_CP,
     Pi_psi=PI_PSI, Bo=BO)`.
   - Add the producer: `res.add_well(0, bhp_psi=BHP_PSI)`.
   - Run the depletion: `res.run(DAYS, DT_DAYS)`.
   - Return the **average reservoir pressure** at the end of the run,
     `float(res.P.mean())` (in psi). This single scalar is our convergence
     *metric*: the number we watch as the grid gets finer.

2. Write `refine(nx_list)` returning a **dict** mapping each `nx` to its metric:
   `{nx: metric_for_nx(nx) for nx in nx_list}`.

3. Call `refine([20, 40, 80])` and store it in `metric_by_nx`.

> **Think about it:** every run depletes the *same* reservoir, so the average
> pressure they report should agree more and more as the cells shrink. The test
> of convergence is that the **successive differences shrink**: the gap between
> the nx=80 and nx=40 answers is smaller than the gap between nx=40 and nx=20.
> A coarse grid over-predicts how fast pressure falls near the well; refining
> resolves that boundary layer and the answer creeps toward the true value by a
> *diminishing* amount each time you double the cells. That diminishing change is
> exactly what "the grid is fine enough" looks like, and why nobody runs a
> million-cell model when ten thousand cells already stopped moving the number.

## Exercise 11.3: Injection-Production Pair
Place a water injector (constant rate = +500 STB/d) at cell 0 and a producer (constant BHP = 2000 psi) at cell 49. Run for 2 years. Plot the pressure profile and discuss the pressure support provided by injection.

---

We'll work the **balanced** version of this problem on OML 58: the case that
used to expose a famous bug in a hand-rolled simulator. Instead of a BHP
producer, drive **both** wells on rate: a water injector adds `+q_stbd` at the
inlet cell (cell 0) and a producer pulls the *same* `-q_stbd` out of the outlet
cell (cell `nx-1`). Every barrel injected is a barrel produced.

Because injection exactly balances production, mass conservation says the
**mean reservoir pressure cannot drift**; it must sit at the initial pressure
`Pi` forever (a few psi of numerical noise at most). What *does* develop is a
steady **pressure gradient**: the injector cell rides above `Pi`, the producer
cell sits below it, and the difference settles to a constant of order **hundreds
of psi**. The old broken simulator got this catastrophically wrong; it reported
gradients of order **1e7 psi** (a unit-area / wrong-source-term bug). A correct,
mass-conserving simulator does not.

The verified `Reservoir1D` simulator and the OML-58 reservoir constants are
embedded for you. **Do not modify them or re-derive the physics.** The constants
are: `NX = 50` cells, `LENGTH_FT = 2500`, `WIDTH_FT = 500`, `HEIGHT_FT = 40`,
`K_MD = 150`, `PHI = 0.22`, `CT_PSI = 1.2e-5`, `MU_CP = 1.1`, `PI_PSI = 4000`,
`BO = 1.2`. Run for `DAYS = 730` (about 2 years) with `DT_DAYS = 10`.

Your tasks:

1. Write `run_pair(q_stbd, days=DAYS, dt_days=DT_DAYS)`:
   - Build a `Reservoir1D` with the OML-58 constants above.
   - `add_well(0, rate_stbd=+q_stbd)`: the injector at the inlet cell.
   - `add_well(NX - 1, rate_stbd=-q_stbd)`: the producer at the outlet cell.
   - `run(days, dt_days)`.
   - Take the final pressure array `P_profile = sim.P` (length `NX`).
   - Compute `Pavg = float(np.mean(P_profile))` (mean reservoir pressure, psi).
   - Compute `gradient = float(P_profile[0] - P_profile[-1])`: injector-cell
     pressure minus producer-cell pressure (psi).
   - Return the tuple `(Pavg, gradient, P_profile)` in that order.

2. Call `run_pair(350.0)` and unpack it into `pavg_psi`, `gradient_psi`, and
   `p_profile` (the 50-cell pressure array).

> **Think about it:** with a balanced pair, `pavg_psi` should land on `4000` psi
> to within rounding while `gradient_psi` comes out a few hundred psi (positive,
> because the injector cell is the high-pressure end). If you ever see a gradient
> in the millions, your transmissibility or source term is wrong; that is the
> exact failure this exercise is built to catch. Why does a stronger injection
> rate widen the gradient but leave the *mean* pressure untouched?

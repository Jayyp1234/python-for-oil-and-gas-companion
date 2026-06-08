## Exercise 11.5: Time Step Sensitivity
Using the implicit simulator, run the same problem with dt = 0.1, 1, 10, and 30 days. Compare the final pressure profiles. How large can you make the time step before accuracy degrades noticeably?

---

Field **OML 58** has a single producer on cell 0 of the 1D model, drawing the
reservoir down against a fixed **bottom-hole pressure of 1000 psi**. You want to
run the same **180-day** depletion several times, each with a different time step
`dt_days`, and ask the engineer's perennial question: *how big can I make the
time step before the answer goes wrong?*

The simulator here is **fully implicit**, which means it is **unconditionally
stable**: unlike an explicit scheme, it will *not* blow up no matter how coarse
the time step is. But stable is not the same as accurate: a coarse `dt_days`
still solves the equations, it just solves them for a slightly different problem,
so the booked average pressure drifts.

The `Reservoir1D` simulator and a `build_model()` helper are embedded; do not
modify them. Reservoir constants are at the top of the file (`NX`, `K_MD`,
`PI_PSI`, etc.). The producer is a **BHP-controlled** well, so the rate it pulls
depends on the evolving pressure field; that is exactly what makes the answer
sensitive to `dt_days`.

Your tasks:

1. Write `final_pavg(dt_days)`.
   - Build a fresh model with `build_model()` (always start from `PI_PSI`).
   - Add the producer: `m.add_well(cell=WELL_CELL, bhp_psi=BHP_PSI)`.
   - Run the depletion: `m.run(SIM_DAYS, dt_days)` (`SIM_DAYS = 180`).
   - Return the **mean reservoir pressure** `float(np.mean(m.P))` in psi.

2. Write `sweep(dt_list)` returning a **dict** mapping each `dt_days` to its
   `final_pavg(dt_days)` (`{dt: final_pavg(dt) for dt in dt_list}`).

3. Call `sweep(DT_LIST)` with `DT_LIST = [1, 10, 30, 90]` and store it in
   `pavg_by_dt`.

> **Think about it:** every `dt_days` returns a finite, physical pressure
> (between the 1000 psi BHP and the 3000 psi initial pressure); that is the
> unconditional stability of the implicit method. The fine-step answers
> *converge*: `final_pavg(1)` and `final_pavg(10)` agree to a few psi out of an
> ~800 psi drawdown. The coarse `dt_days = 90` is still perfectly stable but
> reads about 56 psi too high; it under-resolves the early transient and
> *under-depletes* the field. Compare this with the **explicit** method from
> Exercise 11.4, whose CFL limit for this grid is only about **0.16 days**: an
> explicit run at `dt_days = 1` (let alone 90) would oscillate and diverge. The
> implicit method buys you giant, stable time steps; accuracy is the only end
> thing you trade away.

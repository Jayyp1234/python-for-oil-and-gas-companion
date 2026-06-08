## Exercise 12.8: Gas Lift Optimization

A well produces 800 STB/day under natural flow. Using gas lift injection rates of 200, 500, 1000, 1500, and 2000 Mscf/d, calculate the incremental oil gain for each injection level. Plot oil gain vs. gas injected. At what injection rate does the incremental benefit become uneconomical if gas costs $3/Mscf and oil sells for $75/bbl?

---

We will work this on a tired OML well that *just barely* flows on its own. The
verified Beggs-Brill VLP stack (`tubing_performance` and its PVT helpers) plus
the chapter's `tpr_with_gas_lift(Pwh, depth, tubing_id, rate, gas_injection_rate_mscfd=0)`
are embedded for you. **Do not edit them or re-derive the physics.** Gas lift
lightens the column through `lightening_factor = 1/(1 + 0.0003*gl)` and a
`gravity_reduction = 0.433*0.85*depth*(1 - lightening_factor)` subtracted from
the natural-flow TPR.

The well constants (Exercise 12.8, tuned so natural flow lands near 800 STB/d):
`PE = 3600.0` psi, `PB = 3200.0` psi, `J = 0.85` STB/d/psi, `PWH = 150.0` psi,
`DEPTH = 9000.0` ft, `TUBING_ID = 1.995"`. The injection sweep is
`GL_VALUES = [200.0, 500.0, 1000.0, 1500.0, 2000.0]` Mscf/d, with
`OIL_PRICE = 75.0` ($/bbl) and `GAS_PRICE = 3.0` ($/Mscf).

Your tasks:

1. Write `gaslift_operating_rate(Pe, Pb, J, Pwh, depth, tubing_id, gl_mscfd)`:
   - Build the inverse composite IPR `ipr_pwf(q)` exactly as the chapter does
     (linear above the bubble point, Vogel solved for `Pwf` below it).
   - Form the residual `r(q) = ipr_pwf(q) - tpr_with_gas_lift(Pwh, depth, tubing_id, max(q, 1), gl_mscfd)`.
   - Root-find with `brentq` over `[50, qo_max*0.99]` where `qo_max = J*(Pe-Pb) + J*Pb/1.8`.
   - Return `0.0` on `ValueError` (the well will not flow at that injection level).

2. Write `gaslift_economics(Pe, Pb, J, Pwh, depth, tubing_id, gl_values, oil_price, gas_price)`:
   - Let `q_natural = gaslift_operating_rate(..., 0.0)`.
   - For each `gl` in `gl_values`, compute `q = gaslift_operating_rate(..., gl)`,
     `oil_gain = q - q_natural`, and `net_value = oil_gain*oil_price - gl*gas_price`.
   - Return a list of dicts with keys `gl`, `q`, `oil_gain`, `net_value`
     (one entry per injection level, same order as `gl_values`).

3. Driver: compute
   - `q_natural = gaslift_operating_rate(PE, PB, J, PWH, DEPTH, TUBING_ID, 0.0)`
   - `econ = gaslift_economics(PE, PB, J, PWH, DEPTH, TUBING_ID, GL_VALUES, OIL_PRICE, GAS_PRICE)`
   - `gains = np.array([e["oil_gain"] for e in econ])`
   - `q_at_2000 = gaslift_operating_rate(PE, PB, J, PWH, DEPTH, TUBING_ID, 2000.0)`
   - `gain_at_2000 = float(q_at_2000 - q_natural)`

   The tests read these exact names: `gaslift_operating_rate`, `gaslift_economics`,
   `tpr_with_gas_lift`, `q_natural`, `gains`, `q_at_2000`, `gain_at_2000`.

> **Think about it:** the first slug of gas buys a lot of oil; the last slug
> buys far less. Each extra Mscf injected lightens an already-lighter column, so
> the incremental rate flattens out: diminishing returns. With gas at $3/Mscf
> and oil at $75/bbl the *net* value still climbs across this whole sweep, but
> watch how the slope of `gains` keeps falling. Where would the next Mscf finally
> stop paying for itself?

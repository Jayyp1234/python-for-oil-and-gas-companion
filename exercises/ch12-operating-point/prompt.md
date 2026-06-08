## Exercise 12.6: Operating Point Determination

Using Pe = 4,000 psi, Pb = 2,800 psi, J = 7 STB/day/psi, Pwh = 250 psi, depth = 8,500 ft, and tubing ID = 2.441", find the operating point. Report the rate, flowing BHP, and drawdown.

---

The **operating point** is the single rate at which the reservoir and the tubing
agree: it is where the inflow performance relationship (IPR) and the tubing
performance relationship (TPR) curves intersect. At that rate, the flowing
bottomhole pressure the reservoir can *deliver* exactly equals the pressure the
Beggs-Brill column *requires* to lift that rate to surface. Find that crossing
and you have predicted what the well will actually do.

The full verified Beggs-Brill VLP stack (nine PVT/holdup helpers plus
`tubing_performance`) and the chapter's `find_operating_rate(Pe, Pb, J, Pwh,
depth, tubing_id)` are embedded for you. **Do not modify them or re-derive the
physics.** `find_operating_rate` builds the composite-IPR pressure, wraps
`tubing_performance` as the TPR, forms the residual `IPR(q) - TPR(q)`, and roots
it with `scipy.optimize.brentq`.

Your task: write `operating_point(Pe, Pb, J, Pwh, depth, tubing_id)` that
returns the tuple `(q_op, Pwf_op, drawdown)`:

1. `q_op = find_operating_rate(Pe, Pb, J, Pwh, depth, tubing_id)`, the
   intersection rate, STB/day.
2. `Pwf_op` = the **composite-IPR** flowing bottomhole pressure at `q_op`,
   recomputed from the *same* inverse-IPR closed form `find_operating_rate` uses
   internally:
   - `qb = J * (Pe - Pb)` (the rate at the bubble point)
   - `qo_max = qb + J * Pb / 1.8` (Vogel AOF on the saturated branch)
   - if `q_op <= qb`: straight-line branch, `Pwf = Pe - q_op / J`
   - else (saturated branch): with `frac = (q_op - qb) / (qo_max - qb)`, solve the
     Vogel quadratic `0.8 x**2 + 0.2 x + (frac - 1) = 0` via
     `x = (-0.2 + sqrt(0.04 - 3.2 * (frac - 1))) / 1.6`, then
     `Pwf = max(x * Pb, 0.0)`.
3. `drawdown = Pe - Pwf_op`, the pressure draw the reservoir is seeing, psi.

Embedded constants (verbatim from Exercise 12.6):
`PE = 4000.0`, `PB = 2800.0`, `J = 7.0`, `PWH = 250.0`, `DEPTH = 8500.0`,
`TUBING_ID = 2.441`.

Driver: call it once on the Exercise 12.6 well and expose the named outputs:

```python
q_op, Pwf_op, drawdown = operating_point(PE, PB, J, PWH, DEPTH, TUBING_ID)
pwf_op = float(Pwf_op)        # ~3411.4 psi
drawdown_psi = float(drawdown)  # ~588.6 psi
# q_op ~ 4119.9 STB/day
```

The names the tests read are: `find_operating_rate`, `tubing_performance`,
`operating_point`, `q_op`, `pwf_op`, `drawdown_psi`.

> **Think about it:** at the operating point the IPR and TPR pressures *must*
> be equal; that is the very definition of the crossing, and no hardcoded
> number can force two independent curves to meet at a chosen rate. A higher
> productivity index `J` should push `q_op` up; a larger tubing ID (less
> friction at these rates) should let the well flow at least as fast. Why does
> wider tubing not always help? What happens at very low rates on the
> liquid-loading limb?

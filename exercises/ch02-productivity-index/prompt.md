The **productivity index** (PI, often written as `J`) measures how
efficiently a well converts pressure drawdown into oil flow:

$$J = \frac{q_o}{P_e - P_{wf}}$$

where $q_o$ is the oil rate (bopd), $P_e$ is the average reservoir
pressure (psi), and $P_{wf}$ is the flowing bottomhole pressure (psi).

Write `productivity_index(oil_rate, reservoir_pressure, flowing_pressure)` that:

1. **Validates the inputs.** If `flowing_pressure >= reservoir_pressure`,
   flow would be reversed (or zero). That is a non-physical configuration.
   Raise `ValueError` instead of returning a meaningless number.
2. Returns a tuple `(J, AOF)` where `J` is the productivity index in
   bopd/psi and `AOF = J × P_e` is the **Absolute Open Flow**, the
   theoretical maximum rate if `P_wf` dropped to zero.

Test with: `q_o = 1,200` bopd, `P_e = 4,500` psi, `P_wf = 2,800` psi.

> **Think about it:** is the AOF a realistic production target? What
> happens to the well, the formation, and the recovery factor if you
> actually try to pull `P_wf` down to zero?

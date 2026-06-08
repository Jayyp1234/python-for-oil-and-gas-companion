A drilling engineer must keep the mud weight inside a safe **operating window**.
Heavy enough to prevent a kick, light enough not to fracture the formation.

At 8,000 ft TVD the formation pressure is **3,500 psi** and the fracture
pressure is **5,200 psi**. Hydrostatic pressure obeys

$$P = 0.052 \times MW \times TVD$$

with $MW$ in **ppg**, $TVD$ in **ft**, and $P$ in **psi**.

Compute three values:

1. `mw_min`: the minimum mud weight (ppg) that balances the formation pressure.
2. `mw_max`: the maximum mud weight (ppg) before fracturing.
3. `mw_schedule`: a list of **five** evenly spaced mud weights from `mw_min`
   to `mw_max` inclusive of both endpoints.

> **Think about it:** why do drillers aim for a mud weight slightly *above*
> the minimum rather than exactly at it? What changes the static hydrostatic
> pressure once the mud is actually circulating?

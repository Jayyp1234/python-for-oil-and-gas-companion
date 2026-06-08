## Exercise 14.2: MSE Calculation
Calculate MSE for a well drilled with an 8.5" bit. Plot MSE vs. depth and identify the depth intervals where MSE exceeds 3× the estimated rock strength. What might be causing the inefficiency?

---

We're logging an 8.5" bit through a deep OML-58 hole. **Mechanical Specific
Energy (MSE)** is the single best drilling-efficiency metric: it's the energy
spent destroying a unit volume of rock, in psi. Teale's equation is

$$MSE = \frac{480\,T\,RPM}{D_b^2\,ROP} + \frac{4\,WOB}{\pi\,D_b^2}$$

In a perfectly efficient system MSE would equal the rock's confined compressive
strength (CCS). It never does: friction, vibration and dull cutters waste
energy, so MSE always runs *above* CCS. When MSE climbs past **3× the rock
strength**, the bit is grinding, not cutting, and something is wrong.

The verified `compute_mse(torque_ftlbs, rpm, wob_lbf, rop_fthr, bit_diameter_in)`
is embedded for you (**do not edit it or re-derive the physics.**) Note that it
expects WOB in **lbf**, while field logs report it in **klbf** (thousands of
lbf). A fixed, self-contained `well` DataFrame (300 rows, seed 142) is also
provided with columns `Depth (ft)`, `Torque (ft-lbs)`, `RPM`, `WOB (klbf)` and
`ROP (ft/hr)`. The constant `BIT_DIAMETER = 8.5` (inches).

Your tasks:

1. Write `mse_profile(torque, rpm, wob_klbf, rop, db=BIT_DIAMETER)`:
   - Convert WOB from **klbf to lbf** (multiply by 1000).
   - Call `compute_mse(...)` with the converted WOB and return its result
     (a `numpy.ndarray` of MSE values in psi).

2. Write `flag_inefficient(mse_arr, ccs_arr, factor=3.0)`:
   - Return a **boolean** mask that is `True` wherever `mse > factor * ccs`
     (the book's "3× rock strength" inefficiency threshold).

3. Using the embedded `ccs_estimate(depth) = 5000 + 1.5 * depth` and the `well`
   DataFrame, build these output variables:
   - `mse_arr` = `mse_profile` over the whole well (psi).
   - `mse_mean` = `float(np.mean(mse_arr))`.
   - `ccs_arr` = `ccs_estimate(well["Depth (ft)"])`.
   - `inefficient_mask` = `flag_inefficient(mse_arr, ccs_arr)` (factor 3.0).
   - `inefficient_pct` = percentage of cells flagged inefficient
     (`float(inefficient_mask.mean() * 100)`).

> **Think about it:** the rotary term `480*T*RPM/(Db²*ROP)` dominates. It's
> *inversely* proportional to ROP, so a fast, clean cut keeps MSE low while a
> stalled bit at low ROP sends MSE soaring. The small `4*WOB/(π*Db²)` term is
> only a few hundred psi here. Why does forgetting the klbf→lbf conversion barely
> move MSE, yet still be a real bug you must get right?

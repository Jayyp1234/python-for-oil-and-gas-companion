## Exercise 12.5: Tubing Size Comparison

For a well producing from 10,000 ft TVD with Pwh = 150 psi, calculate and plot TPR curves for tubing IDs of 1.995", 2.441", 2.992", and 3.958". At what rate does friction begin to dominate over gravity for each size?

---

A bigger tubing isn't always better. Gravity dominates the column at low rates
(a wider pipe holds a heavier liquid column), but friction (which scales like
`v^2 / d^5`) explodes at high rates, where the narrow string chokes the well.
The crossover is exactly what an engineer sizing tubing on an OML-58 well needs
to see, and the **vertical lift performance (VLP)** family of TPR curves makes
it visible.

The full **Beggs-Brill (1973)** PVT/VLP stack is embedded for you.
`_api_to_sg`, `_standing_pb`, `_standing_rs`, `_standing_bo`, `_zfac`,
`_mu_oil`, `_mu_gas`, `beggs_brill_gradient`, and `tubing_performance`.
**Do not modify them or re-derive the physics.** The marcher recomputes the
in-situ PVT at the local pressure of every segment, so dissolved gas coming out
of solution actually lightens the column.

The constants (verbatim from Exercise 12.5) are: `DEPTH = 10000.0` ft TVD,
`PWH = 150.0` psi wellhead pressure, and four candidate tubing IDs
`TUBING_IDS = [1.995, 2.441, 2.992, 3.958]` inches.

Your tasks:

1. Write `tpr_for_size(tubing_id, rates, Pwh, depth)`:
   - For each `q` in `rates`, call `tubing_performance(Pwh, depth, tubing_id, q)`
     (default PVT args) to get the required flowing bottomhole pressure.
   - Return a `np.array` of those flowing BHPs, in the same order as `rates`.
   - It must be a faithful wrapper: one `tubing_performance` call per rate, no
     lookup tables, no fudge factors.

2. Build the TPR curves over `RATES = np.array([500.0, 2000.0, 4000.0])`:
   ```python
   tpr_curves = {tid: tpr_for_size(tid, RATES, PWH, DEPTH) for tid in TUBING_IDS}
   ```

3. Pull out these scalar readings the tests look for:
   - `pwf_small_2000 = float(tpr_curves[1.995][1])`, smallest tubing at 2000 STB/d
   - `pwf_large_2000 = float(tpr_curves[3.958][1])`, largest tubing at 2000 STB/d
   - `pwf_small_4000 = float(tpr_curves[1.995][2])`, smallest tubing at 4000 STB/d

> **Think about it:** at 2000 STB/d the small `1.995"` string already needs
> *more* flowing BHP than the wide `3.958"` string; friction is winning. Push
> the rate to 4000 STB/d and the gap blows open. Why does the *largest* tubing
> need the *most* BHP at the very lowest rate (500 STB/d). What is holding that
> well back when the pipe is wide and the velocity is tiny?

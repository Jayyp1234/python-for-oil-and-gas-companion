## Exercise 10.7: Sensitivity Analysis
The OOIP estimate depends on several input parameters. Using the undersaturated reservoir from this chapter, vary each of the following independently by $\pm$20% and record the effect on estimated OOIP:

(a) $c_f$, (b) $c_w$, (c) $S_{wi}$, (d) $B_{oi}$

Create a **tornado chart**: a horizontal bar chart showing how each parameter's uncertainty range affects the result, with the widest-impact parameter at the top. What does this tell you about where to focus your data collection efforts?

---

A single OOIP number from a Havlena-Odeh straight line looks reassuringly
precise, but it is only as good as the inputs you fed it. Before you carry
`ooip_stb = 50 MMSTB` into the field-development plan for the undersaturated
block on **OML 58**, you need to know which inputs the answer actually *leans*
on. That is what a **tornado chart** is for: vary each uncertain parameter over
its plausible band, re-solve for OOIP, and rank the parameters by how far they
move the result. The widest bar is where your money should go on data
acquisition.

You already have the chapter's self-consistent undersaturated dataset wired up
(it solves to `ooip_stb ~= 50e6` STB through the origin with `R^2 ~= 1`). The
embedded helpers `calculate_mbe_terms(...)` and `ooip_through_origin(x, F)` do
the material-balance arithmetic. **Do not reimplement them.** Above the bubble
point the gas term cancels (`Rp - Rs = 0`), so the underground withdrawal is
simply `F = Np * Bo`, and the expansion driving the depletion is `Eo + Efw`.

The four parameters in play are the rock compressibility `cf`, the
connate-water compressibility `cw`, the initial water saturation `swi`, and the
initial oil FVF `boi`. Write:

- **`ooip_for_params(cf, cw, swi, boi)` -> `N`** (a float). Recompute the
  Havlena-Odeh OOIP for the canonical pressure/production history, but with
  these four inputs substituted in. Build the MBE terms, drop the `t = 0` row
  (where `Eo + Efw = 0`), and fit `ooip_through_origin(Eo + Efw, F)`. At the
  base inputs this must return `~= 50e6` STB.

- **`sensitivity(base_params)` -> `dict`** mapping each of `"cf"`, `"cw"`,
  `"swi"`, `"boi"` to a tuple `(N_low, N_high, swing)`, where `N_low` is OOIP
  with that one parameter set to `0.8 * base` (all others at base), `N_high` is
  OOIP at `1.2 * base`, and `swing = abs(N_high - N_low)`. `base_params` is a
  dict with keys `"cf"`, `"cw"`, `"swi"`, `"boi"`.

Then build the **tornado chart**: a horizontal bar (`ax.barh`) per parameter,
sorted so the **largest `swing` sits at the top**. Plot each bar spanning
`N_low -> N_high` (a `left=`/`width=` bar, or center it on the base OOIP) so the
reader sees both the size and the direction of each parameter's pull.

Store the sensitivity result in `tornado` and set
`base_params = {"cf": CF, "cw": CW, "swi": SWI, "boi": BOI}`.

On this dataset the rock compressibility **`cf`** carries the widest swing,
edging out `boi`, with `swi` and `cw` well behind. The reading is blunt: a
`+/-20%` error in `cf` moves the booked OOIP by several MMSTB, so a special
core-analysis program to pin down rock compressibility buys you more certainty
than refining the water properties. Note too that swinging `boi` by a full
`+/-20%` drives the FVF outside its physical band and the straight line stops
making sense: a reminder that a tornado chart shows mathematical leverage, not
a license to perturb every input over the same naive range.

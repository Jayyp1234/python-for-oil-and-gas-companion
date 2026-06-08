## Exercise 10.10: Complete Material Balance Study
Combine everything from this chapter into a complete material balance study:

1. Load the data and calculate all GMBE terms
2. Perform Havlena-Odeh analysis and estimate OOIP
3. Diagnose the drive mechanism
4. Quantify uncertainty by estimating OOIP with $\pm$10% variations in $B_o$, $c_f$, and $S_{wi}$
5. Generate a one-page summary report with plots

Present your results as you would in a reserves review meeting.

---

This is the capstone of the chapter: the **one call** a reservoir engineer makes
when fresh pressure-production data lands on the desk. Everything you built term
by term: underground withdrawal `F`, the expansion drives `Eo`/`Efw`/`Eg`, the
Havlena-Odeh straight line, the drive diagnosis, collapses into a single study
function that returns the numbers you would read out loud in a reserves review.

The **D-Block** on **OML 58** has produced for six pressure steps, all **above
the bubble point** (an undersaturated reservoir). The pressure-production history
and PVT are wired into `starter.py`. Because the reservoir is undersaturated, the
oil *expands* as pressure drops, so `Bo` **rises** from `Boi` toward the bubble
point. `Eo = (Bo - Boi) + (Rsi - Rs) * Bg` is **positive and growing**. With no
gas cap and no water influx, the underground withdrawal is balanced purely by
oil-plus-rock expansion: `F ≈ N * (Eo + Efw)`.

Write one function:

```
material_balance_study(P_psi, Np_stb, Bo, Rs, Bg, Bw, Wp_stb, Gp_scf,
                       Boi, Bgi, Rsi, Swi, cw, cf, Pi)
```

It should call `calculate_mbe_terms(...)` (already provided), fit the
Havlena-Odeh line through the origin with `ooip_through_origin(...)` on
`Eo + Efw` vs `F` (**dropping the t = 0 row**, which sits exactly on the origin)
and return a **dict**:

| key             | value                                                        |
|-----------------|--------------------------------------------------------------|
| `ooip_stb`      | OOIP, the slope `N` of `F` vs `(Eo + Efw)` through the origin |
| `r2`            | the fit `R²` from `ooip_through_origin`                        |
| `drive`         | `'depletion'`, `'water drive'`, or `'gas cap'`               |
| `rf`            | recovery factor so far: `Np_stb[-1] / ooip_stb`              |
| `withdrawal_rb` | total reservoir-barrel withdrawal to date: `F[-1]`           |

**Diagnosing the drive.** Form the drive plot `y = F / (Eo + Efw)` over the
producing steps (skip t = 0). For a pure depletion (volumetric) drive this ratio
is **flat**; it just equals `N` at every step, because there is no extra energy
from a gas cap or aquifer. A **rising** trend means an external drive is feeding
the reservoir. A simple, robust rule: compare the last value to the first.

- If `y[-1] / y[0]` is within a few percent of 1 (flat) -> `'depletion'`.
- If it rises strongly -> `'water drive'`; a milder rise -> `'gas cap'`.

The threshold is yours to pick, but on the D-Block the ratio is essentially **1.0
(a flat line)** so the study must report `drive == 'depletion'`.

For the D-Block you should find **OOIP ≈ 50,000,000 STB** with an essentially
perfect fit (`R² > 0.999`), a recovery factor near **1.9 %** after this much
depletion, and a depletion-drive diagnosis. Call `material_balance_study(...)`
on the wired-in data and store the result in `study`.

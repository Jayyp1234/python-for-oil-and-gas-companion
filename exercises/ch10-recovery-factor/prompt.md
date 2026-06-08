## Exercise 10.9: Recovery Factor Comparison
Using your OOIP estimate from this chapter, calculate the current recovery factor ($R_F = N_p / N$). Then research typical recovery factors for each drive mechanism (depletion, solution gas, water drive, gas cap). Is the current recovery factor consistent with the diagnosed drive mechanism?

---

The OOIP your material-balance work produced is only half the story. A reserves
review wants to know **how far into its life** the reservoir has come, and that
is the recovery factor:

```
RF = Np / N
```

where `Np` is the stock-tank oil produced so far (STB) and `N` is the original
oil in place (STB). It is a pure fraction between 0 and 1.

You are looking at block **OD-12** on **OML 58**. The same undersaturated
pressure-history that gave you the Havlena-Odeh straight line is provided again
below: a six-point survey from initial pressure `Pi = 4000 psi` down to
`3000 psi`, with the matching `Np_stb`, `Bo`, `Rs`, `Bg`, and the rock/fluid
properties. Above the bubble point the underground withdrawal collapses to
`F = Np * Bo` (the gas term cancels because `Rp = Rs`), and the drive plot
`F / (Eo + Efw)` is essentially flat: the signature of a **pure depletion
drive**.

Two MBE helpers are already wired in for you: `calculate_mbe_terms(...)` returns
`F, Eo, Eg, Efw, Rp, dP`, and `ooip_through_origin(x, F)` fits the least-squares
slope of `F` versus `x` through the origin (returning `N` and an `R^2`).

Write two functions:

- `recovery_factor(np_stb, ooip_stb)` -> the fraction `np_stb / ooip_stb`. Keep
  it a plain divide so the hidden tests can call it on any numbers.
- `estimate_ooip()` -> run `calculate_mbe_terms` on the data, build the
  Havlena-Odeh abscissa `x = Eo + Efw`, drop the `t = 0` point (where both `F`
  and `x` are zero), and return `N` from `ooip_through_origin(x[1:], F[1:])`.

Then set:

- `ooip_stb` = `estimate_ooip()`: you should recover `N ≈ 50,000,000 STB`.
- `np_last_stb` = the **last** entry of `Np_stb` (954,191 STB, cumulative to
  date).
- `rf_now` = `recovery_factor(np_last_stb, ooip_stb)`.

You should find `rf_now ≈ 0.019`, under **2 percent** recovered. Put that next
to the rules of thumb for ultimate recovery by drive mechanism:

| drive mechanism      | typical ultimate RF |
|----------------------|---------------------|
| depletion / solution gas | 5 – 20 %        |
| gas-cap expansion    | 20 – 40 %           |
| water drive          | 35 – 60 %           |

For a depletion-drive reservoir the ceiling is only 5 – 20 %, and OD-12 has
produced under 2 % so far; it is **barely into its life**. That single fraction
tells a reserves committee there is a long depletion runway ahead (and that
pressure support, if it can be engineered, is where the upside lives).

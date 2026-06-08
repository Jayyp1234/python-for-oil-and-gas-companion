## Exercise 9.1: Exponential vs. Hyperbolic
A well has the following monthly production data (bbl/d): 1800, 1650, 1520, 1400, 1295, 1200, 1110, 1030, 958, 892, 832, 778. Fit both exponential and hyperbolic models. Which fits better (lower RMSE)? Calculate the EUR for each model assuming an abandonment rate of 25 bbl/d.

---

Well **OD-001** on **OML 58** gave you its first twelve months of oil rate
(bopd), one reading per month at `t = 0, 1, ..., 11`:

```
Q12 = [1800, 1650, 1520, 1400, 1295, 1200, 1110, 1030, 958, 892, 832, 778]
```

You will fit **two** Arps decline models to this history, decide which one
the data prefers, and turn each fit into an **EUR** (Estimated Ultimate
Recovery) at an abandonment rate of `q_abandon_bopd = 25` bopd.

Rates are in **bopd** (bbl/day) and time `t` (and the decline `Di`) is in
**months**, so the embedded EUR integrals come out in `bopd·months`. Multiply
each EUR by `DAYS_PER_MONTH = 30.44` to report it as a volume in **bbl**. That
mirrors the book's own convention.

The Arps rate laws and the closed-form EUR integrals are **already embedded**
for you; do not re-derive them. Write four functions:

- `fit_exponential(t, q) -> (qi_bopd, di_per_month)`: fit
  `arps_exponential` with `curve_fit`, starting guess `p0=[2000, 0.1]`.
- `fit_hyperbolic(t, q) -> (qi_bopd, di_per_month, b_factor)`: fit
  `arps_hyperbolic` with `curve_fit`, `p0=[2000, 0.1, 0.5]` and
  `bounds=([0, 0, 1e-6], [1e5, 5, 1])` so the b-factor stays in `(0, 1)`.
- `rmse(model_q, q) -> float`: root-mean-square error between a model's
  rate vector and the observed rates.
- `compare(t, q, q_abandon_bopd=25) -> dict`: fit both models, then return

  | key            | meaning                                              |
  |----------------|------------------------------------------------------|
  | `rmse_exp`     | RMSE of the exponential fit against `q`              |
  | `rmse_hyp`     | RMSE of the hyperbolic fit against `q`               |
  | `eur_exp_bbl`  | EUR from the exponential fit, in bbl (`eur_exponential` × `DAYS_PER_MONTH`) |
  | `eur_hyp_bbl`  | EUR from the hyperbolic fit, in bbl (`eur_hyperbolic` × `DAYS_PER_MONTH`)   |

Then call `compare(T, Q12)` on the OD-001 history and store the dict in
`result`.

> **Think about it:** the hyperbolic model has one extra free parameter
> (`b_factor`), so it can never fit *worse* than the exponential. Its RMSE
> is at most the exponential's. But a flatter late-life decline (b > 0) also
> means more reserves stay recoverable, so its EUR is the more optimistic
> reserves number. Which one would you book?

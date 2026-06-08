## Exercise 9.8: Portfolio Analysis
Generate synthetic production data for 20 wells with varied parameters. Run the `auto_dca()` function on all of them. Create a summary report that includes: (a) a bar chart ranking wells by remaining reserves, (b) a histogram of $b$-factors across the portfolio, and (c) the total field EUR and cumulative production.

---

You run reserves for the **OML 58** development. There are **20 producing
wells** (OD-001 … OD-020), and reserves review is next week. Doing decline
analysis by hand on each well does not scale, so you build a *portfolio
engine*: one function that fits any well, and one that rolls all 20 up into
a ranked reserves report.

## The portfolio

Twenty deterministic synthetic wells are already defined for you in `WELLS`.
Each is 36 months of **noise-free hyperbolic** production generated from
known Arps parameters (well `i`, `i = 0 … 19`):

- `qi_bopd  = 1000 + 50*i`
- `di_per_month = 0.08 + 0.004*i`
- `b_factor = min(0.4 + 0.02*i, 0.95)`

Each entry is a dict `{"name", "t_months", "q_bopd"}` where `t_months` is
`0, 1, …, 35` and `q_bopd` is the hyperbolic rate from `arps_hyperbolic`.

## What to build

1. **`auto_dca(t_months, q_bopd, q_abandon_bopd=20.0)` → dict.** Fit the
   **hyperbolic** model to one well with `scipy.optimize.curve_fit`, then
   compute its EUR with `eur_hyperbolic`. Return:

   | key            | meaning                                   |
   |----------------|-------------------------------------------|
   | `qi_bopd`      | fitted initial rate                       |
   | `di_per_month` | fitted initial decline                    |
   | `b_factor`     | fitted Arps b-exponent                    |
   | `eur_bbl`      | `eur_hyperbolic(qi, Di, b, q_abandon) * 30.44` |

   Rates `qi_bopd` are in **bbl/day** and `t`/`Di` are **per month**, so the
   raw `eur_hyperbolic` result is in *bopd·months*. Multiply by
   `DAYS_PER_MONTH = 30.44` to report `eur_bbl` as a true volume in **barrels**
   (this matches the book's day/month convention).

   Use bounds that keep the fit physical: `Di > 0` and `0 < b < 1` (so the
   hyperbolic EUR stays finite). A good start point is `p0 = [q_bopd[0],
   0.1, 0.5]`.

2. **`portfolio(wells)` → dict.** Run `auto_dca` on every well and roll up:

   | key         | meaning                                                       |
   |-------------|---------------------------------------------------------------|
   | `summary`   | list of dicts, one per well, each the `auto_dca` result plus the well's `name` (same order as `wells`) |
   | `total_eur_bbl` | sum of every well's `eur_bbl`                             |
   | `ranking`   | the same per-well dicts sorted by `eur_bbl` **descending**    |

3. Run it on `WELLS` and store the result in `result`.

4. **Two plots** (use `plt.subplots(1, 2, ...)`): a **bar chart** of
   `eur_bbl` per well, and a **histogram** of the fitted `b_factor` across
   the portfolio. Label both axes on both panels.

Because the data is noise-free, `curve_fit` recovers the true parameters
almost exactly: your fitted `b_factor` for well 0 should land near `0.40`,
and the whole field EUR should total roughly **16 million barrels** (after the
`* 30.44` day/month conversion).

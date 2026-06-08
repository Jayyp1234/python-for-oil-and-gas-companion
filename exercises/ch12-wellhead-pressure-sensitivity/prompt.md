## Exercise 12.7: Wellhead Pressure Sensitivity

For the well in Exercise 12.6, calculate the operating rate at wellhead pressures ranging from 50 to 600 psi in 50-psi increments. Plot rate vs. Pwh. At what Pwh does the well stop flowing (die)?

---

This is the same OML well from Exercise 12.6 (`Pe = 4000`, `Pb = 2800`,
`J = 7`, `depth = 8500 ft`, `tubing ID = 2.441"`), but now you raise the
**wellhead (backpressure)** in 50-psi steps and watch the operating point
walk along the IPR/TPR intersection, until it doesn't. Past a certain Pwh the
tubing-performance curve no longer crosses the inflow curve at all: the well
**dies**. The verified Beggs-Brill VLP stack and `find_operating_rate()` are
embedded for you. **Do not modify them or re-derive the physics.** When the
IPR and TPR no longer intersect, `find_operating_rate` catches the `brentq`
"no bracket" `ValueError` and returns **`0.0`**; that `0.0` is the *well-dead*
signal you must detect.

The embedded constants (verbatim from Exercise 12.7) are:
`PE = 4000.0`, `PB = 2800.0`, `J = 7.0`, `DEPTH = 8500.0`,
`TUBING_ID = 2.441`, and the sweep grid
`PWH_VALUES = np.arange(50.0, 650.0, 50.0)` (50 → 600 psi in 50-psi steps).

Your tasks:

1. Write `pwh_sweep(Pe, Pb, J, depth, tubing_id, pwh_values)` that returns a
   **numpy array** of operating rates, one entry per `Pwh` in `pwh_values`,
   each obtained from `find_operating_rate(Pe, Pb, J, pwh, depth, tubing_id)`.

2. Write `flowing_limit(rates, pwh_values)` that returns the **lowest** `Pwh`
   at which the rate has dropped to `0.0` (the well dies):
   `min(pwh for pwh, r in zip(pwh_values, rates) if r <= 0.0)`, or `None` if
   the well never dies anywhere in the range.

3. Run the sweep on the embedded well:
   ```python
   rates = pwh_sweep(PE, PB, J, DEPTH, TUBING_ID, PWH_VALUES)
   kill_pwh = flowing_limit(rates, PWH_VALUES)
   ```
   then expose `rate_at_50 = float(rates[0])` and
   `rate_at_250 = float(rates[4])`.

The tests will read these names: `find_operating_rate`, `pwh_sweep`,
`flowing_limit`, `rates`, `kill_pwh`, `rate_at_50`, `rate_at_250`.

> **Think about it:** the rate is nearly flat, even climbing slightly on the
> low-backpressure limb, and then drops *abruptly* to zero once the TPR no
> longer reaches the IPR. The well does not "fade away"; it falls off a cliff
> between two grid points. Why does raising backpressure eventually kill flow
> entirely, and why can no amount of *more* backpressure ever bring it back?

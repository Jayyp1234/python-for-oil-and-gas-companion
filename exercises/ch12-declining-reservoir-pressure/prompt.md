## Exercise 12.9: Declining Reservoir Pressure

A well starts with Pe = 5,000 psi. Over five years, reservoir pressure declines to 3,000 psi in 500-psi increments. For each pressure, calculate the operating point and plot how the production rate changes over time. At what reservoir pressure does the well require artificial lift (natural flow ceases)?

---

We'll work this on an OML-58 oil well. The full Beggs-Brill VLP stack
(`tubing_performance` and its PVT helpers) is embedded for you. **Do not modify
it or re-derive the physics.** You add the *nodal* layer: the operating point is
where the inflow (IPR) and outflow (TPR) curves cross, and as the reservoir
depletes that crossing slides down a J-shaped TPR until, at some pressure, it
disappears entirely and the well **dies** (natural flow ceases, artificial lift
is required).

A real TPR is J-shaped, so the IPR can cross it in **two** places: an unstable
low-rate point on the liquid-loading limb and a stable high-rate point on the
right-hand limb. The well actually flows at the **stable (highest-rate)** crossing.

Your tasks:

1. Write `stable_operating_rate(Pe, Pb, J, Pwh, depth, tubing_id)` returning the
   **stable-limb operating rate**, the *highest-rate* IPR/TPR intersection:
   - Re-derive the inverse composite IPR inline as `ipr_pwf(q)` (linear above the
     bubble point, Vogel below it):
     `qb = J*(Pe - Pb)`, `qo_max = qb + J*Pb/1.8`. For `q <= qb` return
     `Pe - q/J`; otherwise solve Vogel for `Pwf` via the quadratic
     `0.8*x**2 + 0.2*x + (frac - 1) = 0` with `frac = (q - qb)/(qo_max - qb)`,
     `x = (-0.2 + sqrt(0.04 - 3.2*(frac - 1)))/1.6`, returning `max(x*Pb, 0.0)`
     (return `0.0` if the discriminant is negative).
   - Define the residual `r(q) = ipr_pwf(q) - tubing_performance(Pwh, depth, tubing_id, max(q, 1))`.
   - Scan `q` over `np.linspace(50, qo_max*0.99, 400)`, find **all** sign changes
     of `r(q)`, run `brentq` on each bracket, and return the **maximum** root.
   - If there are **no** sign changes, return `0.0`. The well has died and needs
     artificial lift.

2. Write `depletion_profile(Pe_values, Pb, J, Pwh, depth, tubing_id)` returning a
   numpy array of stable operating rates, one per `Pe`.

Embedded constants (Exercise 12.9):
```python
PB = 2800.0           # bubble-point pressure, psi
J = 5.0               # productivity index, STB/d/psi
PWH = 150.0           # wellhead pressure, psi
DEPTH = 8000.0        # TVD, ft
TUBING_ID = 2.992     # 3-1/2" tubing ID, inches
PE_VALUES = np.arange(5000.0, 2999.0, -500.0)   # 5000, 4500, 4000, 3500, 3000
```

Driver (run once, exact output variable names the tests read):
```python
rates = depletion_profile(PE_VALUES, PB, J, PWH, DEPTH, TUBING_ID)
rate_at_5000 = float(rates[0])    # ~8137.3 STB/d
rate_at_3000 = float(rates[-1])   # ~3118.8 STB/d
```
The starter sets `rates`, `rate_at_5000`, and `rate_at_3000` to `None`.

> **Think about it:** the production rate falls monotonically as `Pe` drops, but
> the well does not coast smoothly to zero. Below about 2,300 psi the IPR no
> longer reaches the stable limb of the TPR, so `stable_operating_rate` returns
> `0.0` and the well must go on artificial lift. Why does the *highest* root
> (not the lowest) tell you the rate a well actually flows at, and why does a
> J-shaped TPR mean a well can die long before its pressure hits zero?

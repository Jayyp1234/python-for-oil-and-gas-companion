## Exercise 15.5: Pipeline Pressure Profile
For a 100-mile, 24-inch pipeline operating at 1,200 psia inlet and 800 psia outlet, calculate and plot the pressure at every mile along the pipeline. Is the pressure drop linear?

---

We'll trace the pressure foot-by-foot along a 100-mile, 24-inch OML trunk line
running at **1,200 psia** inlet and **800 psia** outlet. Here's the physics that
makes a gas line different from a water line: in steady horizontal flow with a
**constant** mass rate `q`, the General Flow Equation says it is **P², not P,**
that drops linearly along the pipe. Rearranging `q ∝ sqrt((P1² − P2²)/L)` for a
constant `q` over any partial length `x` gives the exact local pressure:

```
P(x) = sqrt( P1**2 - (P1**2 - P2**2) * x / L )
```

That square-root makes the profile **convex**: pressure falls *slowly* near the
high-pressure inlet and *steeply* near the outlet, so the midpoint pressure sits
**above** the naive linear average `(P1 + P2)/2`. A water engineer who interpolates
linearly will under-predict the line-pack and mis-size compression.

The verified `pipeline_capacity_general` function is embedded for you so you can
confirm the line carries a single constant capacity end to end; **do not modify
it or re-derive the physics.**

Your tasks:

1. Write `pressure_profile(P1, P2, L_miles, n_points)`:
   - Build `x = np.linspace(0, L_miles, n_points)`: distances along the line.
   - For each `x[i]`, compute `P[i] = sqrt(P1**2 - (P1**2 - P2**2) * x[i] / L_miles)`.
     (A vectorized numpy expression over the whole `x` array is fine.)
   - Return the tuple `(x_array, P_array)` in that order, both length `n_points`.

2. Using the embedded constants `P1 = 1200.0`, `P2 = 800.0`, `L_MILES = 100.0`,
   `N_POINTS = 101` (a node every mile, 0..100), call the function and unpack:
   ```python
   x_mi, p_psia = pressure_profile(P1, P2, L_MILES, N_POINTS)
   p_mid = float(p_psia[50])    # pressure at mile 50
   p_at_25 = float(p_psia[25])  # pressure at mile 25
   ```

> **Think about it:** `p_mid` comes out near **1019.8 psia**, comfortably above
> the linear-average **1000**; that gap is the whole point. The endpoints must
> land exactly on 1200 and 800. If you ever code `P(x)` as a straight line, the
> P²-linearity and convexity checks will catch you. Why is the pressure drop per
> mile steeper at the outlet than at the inlet, even though the same gas flows
> through every cross-section?

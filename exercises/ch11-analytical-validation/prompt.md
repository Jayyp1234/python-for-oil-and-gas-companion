## Exercise 11.7: Analytical Validation
The line-source solution for pressure drawdown in an infinite reservoir is $P(r,t) = P_i + \frac{q\mu}{4\pi kh}Ei\left(-\frac{\phi\mu c_t r^2}{4kt}\right)$. Compare the simulator's output at early times (before the pressure front reaches the boundary) to this analytical solution. How close is the numerical result? *Hint:* Use `scipy.special.expi()` for the exponential integral function.

---

A simulator you cannot validate is just an expensive random-number generator. The
**gold-standard check** is to reproduce a problem with a known closed-form answer.
For a single constant-rate well in an *effectively infinite* reservoir at **early
time**, the pressure drawdown follows the **line-source (exponential-integral)**
solution

$$\Delta P(r,t) = P(r,t) - P_i = -\frac{70.6\,q\,B\,\mu}{k\,h}\;\operatorname{Ei}\!\left(-\frac{948\,\phi\,\mu\,c_t\,r^2}{k\,t}\right)$$

where $\operatorname{Ei}$ is the exponential integral (`scipy.special.expi`). This
is a **radial** solution, so the embedded simulator here is a *radial* version of
the implicit single-phase model, same verified numerics (harmonic-mean
$kh$ transmissibility, implicit tridiagonal solve, $C = V_b\phi c_t/(5.615\,\Delta t)$
accumulation, $\beta = 1.127\times10^{-3}$, a rate well adds $q\,B$ to the RHS) but
on a logarithmic radial grid so it can be compared to $\operatorname{Ei}$.

Reservoir **OD-021** on OML 58: $P_i = 4000$ psi, $k = 80$ md, $\phi = 0.22$,
$c_t = 1.0\times10^{-5}$ psi$^{-1}$, $\mu = 1.0$ cp, $h = 40$ ft, $B = 1.0$. A
single producer at the wellbore pulls $q = 300$ STB/d. The grid runs from
$r_w = 0.25$ ft to $r_e = 20000$ ft (far enough that the pressure front never
reaches it in $t = 3$ days. The reservoir is *infinite-acting*).

**Two sign / unit conventions to respect (this is where everyone slips):**

- **Producer rate is negative.** The simulator adds `rate_stbd*B` to the RHS, so a
  producer is `add_well(0, rate_stbd=-q_stbd)`. Pass that **same negative** `q` to
  `ei_drawdown` so both come out *negative* (a drawdown, not a buildup).
- **The `948` constant is the field-units form for `t` in HOURS.** The simulator
  marches in **days**, so convert: `t_hours = t_days * 24` before calling
  `ei_drawdown`.

Your tasks (the radial `Reservoir1D` is embedded; do **not** edit it):

1. Write `ei_drawdown(r, t, q, k, phi, mu, ct, h, B)` to return the line-source
   $\Delta P$ above using `expi`. With a producer (`q < 0`) the result must be
   **negative**.

2. Write `simulate_drawdown(nr=NR, r_obs_ft=R_OBS_FT)`:
   - Build `Reservoir1D(nr, RW_FT, RE_FT, H_FT, K_MD, PHI, CT_PSI, MU_CP, PI_PSI, BO)`.
   - Add a producer at the innermost cell: `add_well(0, rate_stbd=-Q_STBD)`.
   - Run for `T_DAYS` with step `DT_DAYS`.
   - Find the cell whose center radius `res.r` is closest to `r_obs_ft`
     (`int(np.argmin(np.abs(res.r - r_obs_ft)))`).
   - Return a tuple `(r_mid_ft, dP_sim_psi)` = that cell's center radius and its
     drawdown `res.P[cell] - PI_PSI`.

3. Call `simulate_drawdown()` and store the tuple in `sim_result`. Then compute the
   analytical drawdown at that **same radius and time** (remember: hours!) into
   `dP_ei_psi`, and the relative error
   `rel_err = abs(dP_sim_psi - dP_ei_psi) / abs(dP_ei_psi)` into `rel_err`.

> **Think about it:** at $r \approx 75$ ft and $t = 3$ days the simulator and the
> Ei prediction should agree to better than 1 %. Drawdown is *linear* in rate
> (double $q$, double $\Delta P$) and *shrinks* with radius. Why does the match
> degrade if you (a) forget to convert days to hours, or (b) shrink $r_e$ so the
> front reaches the boundary before $t = 3$ days?

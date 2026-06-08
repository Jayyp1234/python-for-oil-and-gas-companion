import numpy as np

# ── (a) FRESH well: inputs the visible tests never used ──────────────────
# Different reservoir, bubble point, J, depth, and a longer Pwh grid. A
# hardcoded base-well rates array cannot survive this.
Pe2, Pb2, J2, depth2, tid2 = 4500.0, 3200.0, 9.0, 9000.0, 2.441
pwh2 = np.arange(50.0, 800.0, 50.0)   # 50 -> 750 psi

r2 = pwh_sweep(Pe2, Pb2, J2, depth2, tid2, pwh2)
k2 = flowing_limit(r2, pwh2)

expect_true(len(r2) == len(pwh2),
            name="fresh well: rates has one entry per Pwh")

# ── (b) Independent recompute WITHOUT calling pwh_sweep ───────────────────
# Rebuild the sweep by calling the verified find_operating_rate directly for
# each Pwh. pwh_sweep must reproduce this element for element.
_ref = np.array([
    find_operating_rate(Pe2, Pb2, J2, pwh, depth2, tid2)
    for pwh in pwh2
])
expect_true(np.allclose(np.asarray(r2, dtype=float), _ref, atol=1.0),
            name="fresh sweep matches an independent find_operating_rate loop",
            hint="Each rate must come from find_operating_rate(Pe,Pb,J,pwh,depth,tid).")

# Independently recompute the kill point: smallest Pwh whose reference rate <= 0.
_dead_ref = [pwh for pwh, r in zip(pwh2, _ref) if r <= 0.0]
_kill_ref = min(_dead_ref) if _dead_ref else None
expect(k2, _kill_ref, tol={"abs": 1.0},
       name="fresh well: flowing_limit matches the independent kill point",
       hint="flowing_limit is the lowest Pwh at which the recomputed rate is 0.")

# ── (c) Physical-relationship invariants (the Exercise-12.7 lesson) ───────
rates_arr = np.asarray(rates, dtype=float)
pwh_arr = np.asarray(PWH_VALUES, dtype=float)

# (i) Overall downtrend on the live limb: backpressure costs rate. There is a
# tiny non-monotone wiggle on the low-Pwh loading limb, so we enforce the
# *net* trend -- the first live rate exceeds the last live rate before death.
_pos = rates_arr[rates_arr > 0.0]
expect_true(len(_pos) >= 2,
            name="the well has a live region of several backpressures")
expect_true(_pos[0] > _pos[-1],
            name="net downtrend on live limb: first live rate > last live rate",
            hint="Raising backpressure eats into the operating rate overall.")

# (ii) Once dead, it STAYS dead: every Pwh at or above the kill point gives 0.
# The IPR and TPR no longer intersect there, so no operating point exists.
expect_true(np.all(rates_arr[pwh_arr >= kill_pwh] <= 0.0),
            name="all backpressures at or above kill_pwh give a dead (0) well",
            hint="Past the kill point the TPR never reaches the IPR again.")

# (iii) Raising backpressure can never REVIVE a dead well: there is no Pwh
# strictly above kill_pwh that flows. (Same invariant, stated as no-revival.)
_above_kill = rates_arr[pwh_arr > kill_pwh]
expect_true(_above_kill.size == 0 or np.all(_above_kill <= 0.0),
            name="more backpressure never revives a dead well")

# (iv) The well must actually flow somewhere at low backpressure.
expect_true(rates_arr[0] > 0.0,
            name="well is alive at the lowest backpressure on the grid")

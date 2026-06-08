import numpy as np


# ── (a) FRESH inputs the visible tests never used ────────────────────────
# A different tubing ID (2.992"), a different rate (3000 STB/d), a different
# wellhead pressure (200 psi) and a different depth (9000 ft).  A solution that
# returns a hardcoded constant cannot survive this.
pwf_fresh = tpr_for_size(2.992, np.array([3000.0]), 200.0, 9000.0)[0]

# ── (b) Independent recompute WITHOUT calling tpr_for_size ───────────────
# tpr_for_size must be a faithful wrapper around tubing_performance, not a
# lookup table.  Call the embedded VLP directly and demand an exact match.
_pwf_direct = tubing_performance(200.0, 9000.0, 2.992, 3000.0)
expect(pwf_fresh, _pwf_direct, tol={"abs": 1e-6},
       name="tpr_for_size faithfully wraps tubing_performance (exact match)",
       hint="Each entry must be tubing_performance(Pwh, depth, id, q) -- no fudge.")

# The fresh BHP is still field-realistic (2-phase VLP at 9000 ft).
expect_true(2000.0 < pwf_fresh < 6000.0,
            name="fresh-input BHP is physical (O(1000s) psi)")

# Order preserved across multiple fresh rates (a list, not a scalar lookup).
_multi = tpr_for_size(2.992, np.array([1000.0, 3000.0]), 200.0, 9000.0)
expect_true(len(_multi) == 2,
            name="tpr_for_size returns one entry per rate")
expect(_multi[1], _pwf_direct, tol={"abs": 1e-6},
       name="second fresh entry matches its own direct VLP call")

# ── Constants must be the verbatim Exercise-12.5 values ─────────────────
expect(DEPTH, 10000.0, tol={"abs": 1e-9}, name="DEPTH = 10000 ft TVD")
expect(PWH, 150.0, tol={"abs": 1e-9}, name="PWH = 150 psi")
expect_true(TUBING_IDS == [1.995, 2.441, 2.992, 3.958],
            name="TUBING_IDS are the four candidate sizes")

# ── (c-i) HIGH-RATE: friction dominates -> BHP strictly decreases in ID ──
# At 4000 STB/d the frictional loss (~v^2/d^5) swamps gravity, so a WIDER
# string needs LESS bottomhole pressure.  Strictly decreasing across all four.
_hi = {tid: tpr_for_size(tid, np.array([4000.0]), PWH, DEPTH)[0]
       for tid in TUBING_IDS}
expect_true(_hi[1.995] > _hi[2.441] + 1.0,
            name="@4000 STB/d: 1.995\" needs more BHP than 2.441\" (friction)")
expect_true(_hi[2.441] > _hi[2.992] + 1.0,
            name="@4000 STB/d: 2.441\" needs more BHP than 2.992\" (friction)")
expect_true(_hi[2.992] > _hi[3.958] + 1.0,
            name="@4000 STB/d: 2.992\" needs more BHP than 3.958\" (friction)")

# ── (c-ii) Friction grows with rate on the stable upper limb ────────────
# For a fixed string, raising the rate from 2000 to 4000 STB/d raises the
# required BHP (we are on the friction-dominated limb of the J-curve).
_q2000 = tpr_for_size(2.441, np.array([2000.0]), PWH, DEPTH)[0]
_q4000 = tpr_for_size(2.441, np.array([4000.0]), PWH, DEPTH)[0]
expect_true(_q4000 > _q2000 + 1.0,
            name="2.441\": BHP rises from 2000 to 4000 STB/d (friction growth)",
            hint="On the upper limb of the TPR curve, more rate -> more loss.")

# ── (c-iii) Wellhead pressure pushes the whole column up ────────────────
# Raising Pwh by 100 psi raises the required BHP for the same rate and size.
_pwh250 = tpr_for_size(2.441, np.array([2000.0]), 250.0, DEPTH)[0]
_pwh150 = tpr_for_size(2.441, np.array([2000.0]), 150.0, DEPTH)[0]
expect_true(_pwh250 > _pwh150 + 1.0,
            name="raising Pwh by 100 psi raises required BHP (same rate/size)",
            hint="The VLP marches down FROM Pwh, so a higher start lifts the BHP.")

# ── Independent recompute of the headline 2000-STB/d readings ───────────
# Rebuild the small/large 2000-STB/d BHPs straight from tubing_performance and
# confirm tpr_curves reports exactly those numbers.
_small2000_direct = tubing_performance(PWH, DEPTH, 1.995, 2000.0)
_large2000_direct = tubing_performance(PWH, DEPTH, 3.958, 2000.0)
expect(pwf_small_2000, _small2000_direct, tol={"abs": 1e-6},
       name="pwf_small_2000 equals its independent VLP recompute")
expect(pwf_large_2000, _large2000_direct, tol={"abs": 1e-6},
       name="pwf_large_2000 equals its independent VLP recompute")
expect(pwf_small_4000, tubing_performance(PWH, DEPTH, 1.995, 4000.0),
       tol={"abs": 1e-6},
       name="pwf_small_4000 equals its independent VLP recompute")

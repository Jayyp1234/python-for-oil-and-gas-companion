import numpy as np


# ── Fresh inputs the visible tests never used ────────────────────────────
# Different base diameter (24 in) and capacities (200 -> 320 MMscf/d).
# A hardcoded (60, 15.42, 23.28) cannot survive this.
_ld2 = loop_design(24.0, 200.0, 320.0)
_q_loop2 = _ld2['q_loop']
_D_loop2 = _ld2['D_loop']
_D_single2 = _ld2['D_single']

expect(_q_loop2, 120.0, tol={"abs": 1e-6},
       name="fresh: loop capacity is the deficit (320 - 200 = 120 MMscf/d)")
expect(_D_loop2, 24.0 * (120.0 / 200.0) ** (3/8), tol={"abs": 1e-6},
       name="fresh: loop diameter follows the (3/8) scaling at new base")
expect(_D_single2, 24.0 * (320.0 / 200.0) ** (3/8), tol={"abs": 1e-6},
       name="fresh: single-replacement diameter follows the (3/8) scaling at new base")

# ── Independent recompute via the EMBEDDED weymouth (a genuine 2nd route) ─
# Pick an arbitrary but consistent operating point. The student's diameters
# were derived from the q ~ D**(8/3) shortcut; here we verify the SAME
# diameters through the full Weymouth correlation instead of the shortcut.
_P1, _P2, _L, _g, _T, _Z = 1000.0, 600.0, 100.0, 0.65, 80.0, 0.92

# Weymouth capacity at the existing diameter and at the computed loop diameter.
_w_existing = weymouth(_P1, _P2, 24.0, _L, _g, _T, _Z)
_w_loop = weymouth(_P1, _P2, _D_loop2, _L, _g, _T, _Z)

# The capacity RATIO the loop adds, measured through real Weymouth flow, must
# equal the demanded q_loop / q_existing ratio (this is the looping premise).
expect(_w_loop / _w_existing, _q_loop2 / 200.0, tol={"rel": 1e-3},
       name="Weymouth flow ratio at D_loop reproduces q_loop/q_existing",
       hint="A correctly sized loop carries exactly the deficit fraction.")

# ── Capacities ADD: existing + loop must meet the demand ─────────────────
# Scale the arbitrary Weymouth point so the existing pipe maps to 200 MMscf/d,
# then check existing-line flow + loop-line flow >= demand (320).
_scale = 200.0 / _w_existing
_combined = _scale * (_w_existing + _w_loop)
expect(_combined, 320.0, tol={"rel": 1e-3},
       name="existing-line + loop-line Weymouth capacity meets the 320 MMscf/d demand",
       hint="Parallel pipes between the same pressures add their flow rates.")

# ── Looping uses two SMALLER pipes than one big replacement diameter ─────
# A single pipe carrying the full demand needs more cross-section than the
# existing line, but its diameter is LESS than D_existing + D_loop because
# capacity grows as D**(8/3), not linearly in D.
expect_true(_D_single2 < 24.0 + _D_loop2,
            name="single-replacement diameter < D_existing + D_loop (D**(8/3) non-linearity)",
            hint="Two modest pipes beat one pipe of their summed diameter.")
expect_true(_D_single2 > 24.0,
            name="single replacement is bigger than the existing line")
expect_true(_D_loop2 < 24.0,
            name="loop (deficit-only) is smaller than the existing line")

# ── Weymouth exponent check: q ~ D**(8/3) ────────────────────────────────
# Doubling the diameter multiplies capacity by 2**(8/3). This pins the
# exponent that the (3/8) inversion relies on -- a fabricated diameter set
# cannot satisfy this independent correlation identity.
_w_D = weymouth(_P1, _P2, 12.0, _L, _g, _T, _Z)
_w_2D = weymouth(_P1, _P2, 24.0, _L, _g, _T, _Z)
expect(_w_2D / _w_D, 2 ** (8/3), tol={"rel": 1e-4},
       name="Weymouth capacity scales as D**(8/3) (doubling D gives 2**(8/3))")

# ── Monotonicity: more deficit -> bigger loop, at fixed base ─────────────
_small_loop = loop_design(24.0, 200.0, 260.0)['D_loop']   # 60 MMscf/d deficit
_big_loop = loop_design(24.0, 200.0, 360.0)['D_loop']     # 160 MMscf/d deficit
expect_true(_big_loop > _small_loop,
            name="a larger demand deficit requires a larger loop diameter")

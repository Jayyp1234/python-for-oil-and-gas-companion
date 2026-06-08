import numpy as np


# ── (a) Numerical-derivative cross-check on FRESH injection rates ────────
# The marginal gain IS the derivative of gas_lift_response. We recompute it
# independently with a central finite difference on the embedded (verified)
# gas_lift_response -- NOT by calling marginal_gain -- at rates the visible
# tests never used. A hardcoded array of the five book values cannot pass.
_h = 1e-3
for _G in (50.0, 250.0, 750.0, 1500.0):
    _num = (gas_lift_response(Q_BASE, _G + _h, A_GAIN, B_HALF)
            - gas_lift_response(Q_BASE, _G - _h, A_GAIN, B_HALF)) / (2 * _h)
    expect(float(marginal_gain(_G, A_GAIN, B_HALF)), float(_num), tol={"rel": 1e-4},
           name=f"marginal_gain at G={_G:g} matches numerical dq/dG of gas_lift_response",
           hint="marginal_gain must equal the slope of gas_lift_response.")

# ── (b) FRESH curve params: independent threshold solve + round-trip ─────
# Different curve (a=400, b=350) and a different target (0.05 STB/Mscf).
# Recompute G = sqrt(a*b/target) - b from scratch and compare.
_a2, _b2, _tgt2 = 400.0, 350.0, 0.05
_g_fresh = np.sqrt(_a2 * _b2 / _tgt2) - _b2
expect(float(gas_rate_at_marginal(_tgt2, _a2, _b2)), float(_g_fresh), tol={"rel": 1e-6},
       name="gas_rate_at_marginal matches sqrt(a*b/target)-b for fresh params",
       hint="Invert a*b/(b+G)**2 = target for G.")

# Round-trip: feeding that injection rate back into marginal_gain must
# reproduce the target exactly. A fabricated constant breaks this.
expect(float(marginal_gain(_g_fresh, _a2, _b2)), _tgt2, tol={"rel": 1e-6},
       name="round-trip: marginal_gain at the solved rate equals the target",
       hint="marginal_gain(gas_rate_at_marginal(t)) == t.")

# ── (c) Physical-relationship anchors ───────────────────────────────────
# Initial slope at G=0 equals a/b (= 3.0 for the book well).
expect(float(marginal_gain(0.0, A_GAIN, B_HALF)), A_GAIN / B_HALF, tol={"rel": 1e-9},
       name="initial marginal gain at G=0 equals a/b",
       hint="At G=0, a*b/(b+0)**2 = a/b.")

# Marginal gain decays toward 0 as injection grows very large.
expect(float(marginal_gain(1e9, A_GAIN, B_HALF)), 0.0, tol={"abs": 1e-6},
       name="marginal gain -> 0 as injection -> infinity (saturation)")

# Marginal gain is strictly positive at every test rate (oil always rises,
# just by less and less).
_marg = np.asarray(marginal_gain(TEST_RATES, A_GAIN, B_HALF), dtype=float)
expect_true(np.all(_marg > 0.0),
            name="marginal gain is positive everywhere (more gas never reduces oil)")

# The solved threshold genuinely sits where marginal_gain crosses 0.1: the
# marginal gain just below it exceeds 0.1 and just above it is under 0.1.
_gt = float(gas_rate_at_marginal(MARGINAL_THRESHOLD, A_GAIN, B_HALF))
expect_true(float(marginal_gain(_gt - 1.0, A_GAIN, B_HALF)) > MARGINAL_THRESHOLD
            > float(marginal_gain(_gt + 1.0, A_GAIN, B_HALF)),
            name="marginal gain crosses 0.1 STB/Mscf exactly at g_threshold")

# g_threshold round-trips for the BOOK well too.
expect(float(marginal_gain(_gt, A_GAIN, B_HALF)), MARGINAL_THRESHOLD, tol={"rel": 1e-6},
       name="book-well round-trip: marginal_gain at g_threshold equals 0.1")

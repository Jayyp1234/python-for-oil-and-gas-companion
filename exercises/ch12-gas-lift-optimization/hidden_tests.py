import numpy as np


# ── (a) FRESH well + fresh injection levels the visible tests never used ──
# A hardcoded base-well answer cannot survive a different reservoir.
Pe2, Pb2, J2 = 3500.0, 3200.0, 0.9
Pwh2, depth2, tid2 = 150.0, 9000.0, 1.995
gl2 = [300.0, 800.0, 1600.0]

_qnat2 = gaslift_operating_rate(Pe2, Pb2, J2, Pwh2, depth2, tid2, 0.0)
_r800 = gaslift_operating_rate(Pe2, Pb2, J2, Pwh2, depth2, tid2, 800.0)

expect_true(_r800 > 0.0,
            name="fresh well flows under 800 Mscf/d gas lift",
            hint="A lighter column lets even a weak reservoir push fluid up.")


# ── (b) Independent recompute of the gas-lifted operating point ──────────
# Re-derive the inverse composite IPR inline and intersect it with the
# (verified, fair-to-reuse) tpr_with_gas_lift via an independent scan +
# bisection -- no call to the student's gaslift_operating_rate.
def _ipr_pwf_indep(q, Pe, Pb, J):
    qb = J * (Pe - Pb)
    qo_max = qb + J * Pb / 1.8
    if q <= qb:
        return Pe - q / J
    frac = (q - qb) / (qo_max - qb)
    a, b, c = 0.8, 0.2, (frac - 1)
    disc = b * b - 4 * a * c
    if disc < 0:
        return 0.0
    x = (-b + np.sqrt(disc)) / (2 * a)
    return max(x * Pb, 0.0)


def _resid_indep(q, Pe, Pb, J, Pwh, depth, tid, gl):
    return _ipr_pwf_indep(q, Pe, Pb, J) - tpr_with_gas_lift(Pwh, depth, tid, max(q, 1), gl)


def _root_indep(Pe, Pb, J, Pwh, depth, tid, gl):
    qo_max = J * (Pe - Pb) + J * Pb / 1.8
    qs = np.linspace(50.0, qo_max * 0.99, 4000)
    prev_q = qs[0]
    prev_r = _resid_indep(prev_q, Pe, Pb, J, Pwh, depth, tid, gl)
    for q in qs[1:]:
        r = _resid_indep(q, Pe, Pb, J, Pwh, depth, tid, gl)
        if (prev_r < 0) != (r < 0):
            a, b = prev_q, q
            fa = _resid_indep(a, Pe, Pb, J, Pwh, depth, tid, gl)
            for _ in range(100):
                m = 0.5 * (a + b)
                fm = _resid_indep(m, Pe, Pb, J, Pwh, depth, tid, gl)
                if (fa < 0) != (fm < 0):
                    b = m
                else:
                    a, fa = m, fm
            return 0.5 * (a + b)
        prev_q, prev_r = q, r
    return 0.0


_root = _root_indep(Pe2, Pb2, J2, Pwh2, depth2, tid2, 800.0)
expect(_r800, _root, tol={"abs": 5.0},
       name="gas-lifted operating point matches an independent root-find",
       hint="Intersect the inverse composite IPR with the gas-lifted TPR.")

# Independently recompute the economics net value for the fresh gl = 800 level.
_econ2 = gaslift_economics(Pe2, Pb2, J2, Pwh2, depth2, tid2, gl2, 75.0, 3.0)
_net800 = (_root - _qnat2) * 75.0 - 800.0 * 3.0
expect(_econ2[1]["net_value"], _net800, tol={"abs": 1.0},
       name="economics net_value matches an independent recompute (gl = 800)",
       hint="net_value = (q - q_natural)*oil_price - gl*gas_price.")
expect_true(len(_econ2) == len(gl2),
            name="economics returns one entry per fresh injection level")


# ── (c) Physical / economic relationships (the Exercise-12.8 lesson) ─────
def _q(gl):
    return gaslift_operating_rate(PE, PB, J, PWH, DEPTH, TUBING_ID, gl)


# (i) Gas lift MUST raise the rate above natural flow.
expect_true(_q(1000.0) > q_natural,
            name="1000 Mscf/d gas lift raises the rate above natural flow",
            hint="Lightening the column always helps an oil-loaded well.")

# (ii) MONOTONIC lift benefit: operating rate strictly increases with injection.
_q0, _q500, _q1000, _q2000 = _q(0.0), _q(500.0), _q(1000.0), _q(2000.0)
expect_true(_q0 < _q500 < _q1000 < _q2000,
            name="operating rate increases monotonically with injection over [0, 2000]",
            hint="More gas -> lighter column -> higher operating rate.")

# (iii) DIMINISHING returns: the incremental oil per extra slug of gas shrinks.
# This is the economic core of the exercise -- the response flattens.
_q1500 = _q(1500.0)
expect_true((_q2000 - _q1500) < (_q1000 - _q500),
            name="diminishing returns: late injection adds less oil than early injection",
            hint="lightening_factor = 1/(1+0.0003*gl) saturates, so each extra Mscf does less.")

# (iv) net_value is computed correctly for the base case at gl = 200.
expect(econ[0]["net_value"], float(gains[0]) * 75.0 - 200.0 * 3.0, tol={"abs": 1e-6},
       name="base-case net_value at gl = 200 equals gains[0]*75 - 200*3",
       hint="net_value = oil_gain*oil_price - gl*gas_price.")

# (v) The reported gain_at_2000 really is q_at_2000 minus the natural rate.
expect(gain_at_2000, float(q_at_2000 - q_natural), tol={"abs": 1e-6},
       name="gain_at_2000 equals q_at_2000 - q_natural")

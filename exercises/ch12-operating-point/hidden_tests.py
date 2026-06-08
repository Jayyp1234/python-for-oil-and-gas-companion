import numpy as np


# ── (a) FRESH well the visible tests never touched ───────────────────────
# A hardcoded (4119.9, 3411.4, 588.6) cannot survive a different well.
PE2 = 4500.0
PB2 = 3200.0
J2 = 9.0
PWH2 = 200.0
DEPTH2 = 9200.0
TID2 = 2.441

q2, pwf2_raw, dd2_raw = operating_point(PE2, PB2, J2, PWH2, DEPTH2, TID2)
pwf2 = float(pwf2_raw)
dd2 = float(dd2_raw)

expect_true(q2 > 0, name="fresh well: flows naturally (q_op > 0)")
expect_true(0 < pwf2 < PE2,
            name="fresh well: flowing BHP between 0 and reservoir pressure")


# ── (b) Independent recompute WITHOUT calling operating_point ────────────
# Re-derive the inverse composite-IPR inline and find the IPR=TPR root with a
# from-scratch linspace bracket + manual bisection (NOT brentq via the student
# function). This must land on the same operating point.
def _ipr_pw_ref(q, Pe, Pb, J):
    qb = J * (Pe - Pb)
    qo_max = qb + J * Pb / 1.8
    if q <= qb:
        return Pe - q / J
    frac = (q - qb) / (qo_max - qb)
    disc = 0.04 - 3.2 * (frac - 1)
    if disc < 0:
        return 0.0
    x = (-0.2 + np.sqrt(disc)) / 1.6
    return max(x * Pb, 0.0)

def _root_ref(Pe, Pb, J, Pwh, depth, tid):
    def r(q):
        return _ipr_pw_ref(q, Pe, Pb, J) - tubing_performance(Pwh, depth, tid, max(q, 1.0))
    qb = J * (Pe - Pb)
    qo_max = qb + J * Pb / 1.8
    qs = np.linspace(50.0, qo_max * 0.99, 400)
    lo = hi = None
    prev = r(qs[0])
    for k in range(1, len(qs)):
        cur = r(qs[k])
        if prev * cur <= 0:
            lo, hi = qs[k - 1], qs[k]
            break
        prev = cur
    if lo is None:
        return 0.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if r(lo) * r(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)

_root = _root_ref(PE2, PB2, J2, PWH2, DEPTH2, TID2)
_pwf_ref = _ipr_pw_ref(_root, PE2, PB2, J2)

expect(q2, _root, tol={"abs": 5.0},
       name="fresh-well operating rate matches an independent scan+bisection root",
       hint="The IPR=TPR crossing is unique; an independent root-finder finds the same q.")
expect(pwf2, _pwf_ref, tol={"abs": 5.0},
       name="fresh-well flowing BHP matches the independent inverse-IPR recompute")


# ── (c) Physical relationships ───────────────────────────────────────────
# Central anti-hardcode invariant: AT the operating point, IPR pressure and
# TPR pressure are EQUAL (that is the definition of the crossing). No fabricated
# rate can make two independent curves meet at a chosen point.
_ipr_at_qop = _ipr_pw_ref(q_op, PE, PB, J)
_tpr_at_qop = tubing_performance(PWH, DEPTH, TUBING_ID, max(q_op, 1.0))
expect(_ipr_at_qop, _tpr_at_qop, tol={"abs": 5.0},
       name="IPR pressure == TPR pressure at the operating point (curves cross)",
       hint="The operating point is where inflow and tubing pressures match.")

# Same equality on the fresh well.
expect(_ipr_pw_ref(q2, PE2, PB2, J2),
       tubing_performance(PWH2, DEPTH2, TID2, max(q2, 1.0)),
       tol={"abs": 5.0},
       name="fresh well: IPR pressure == TPR pressure at its operating point")

# drawdown bookkeeping holds on the fresh well too.
expect(dd2, PE2 - pwf2, tol={"abs": 1.0},
       name="fresh well: drawdown = Pe - Pwf")

# Monotone sensitivity: a HIGHER productivity index raises the operating rate.
q_highJ = operating_point(PE, PB, J * 1.5, PWH, DEPTH, TUBING_ID)[0]
expect_true(q_highJ > q_op,
            name="higher J raises the operating rate (stronger inflow)",
            hint="More productive reservoir -> the IPR delivers more at any Pwf.")

# A LARGER tubing (less friction at these rates) flows at least as fast.
q_bigtbg = operating_point(PE, PB, J, PWH, DEPTH, 2.992)[0]
expect_true(q_bigtbg >= q_op,
            name="larger tubing (2.992 in) gives q_op >= the 2.441-in result",
            hint="Bigger ID -> lower friction loss -> the TPR allows more rate.")

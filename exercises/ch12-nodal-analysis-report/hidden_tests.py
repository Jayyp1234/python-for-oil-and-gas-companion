import numpy as np


# ── (a) FRESH well the visible tests never used ─────────────────────────
# Different Pe/Pb/J/Pwh/depth -- a hardcoded report dict cannot survive this.
_FRESH = {'Pe': 4500.0, 'Pb': 3200.0, 'J': 9.0,
          'Pwh': 200.0, 'depth': 9200.0, 'tubing_id': 2.441}
report2 = nodal_report(_FRESH)

expect_true({'q_op', 'pwf_op', 'drawdown', 'aof',
             'sensitivity', 'tornado', 'recommendation'}.issubset(set(report2.keys())),
            name="fresh well: report has all required sections")
expect_true(all(len(v) == 3 for v in report2['sensitivity'].values()),
            name="fresh well: every parameter has low/base/high rates")


# ── (b1) Independent recompute of aof for the fresh well ────────────────
# Closed-form composite AOF, computed without touching nodal_report.
_aof_fresh = _FRESH['J'] * (_FRESH['Pe'] - _FRESH['Pb']) + _FRESH['J'] * _FRESH['Pb'] / 1.8
expect(report2['aof'], _aof_fresh, tol={"abs": 1e-6},
       name="fresh well: aof matches J*(Pe-Pb) + J*Pb/1.8 exactly",
       hint="aof must come straight from the composite-IPR formula.")


# ── (b2) Independent recompute of the base operating rate (fresh well) ──
# Re-derive q_op by a from-scratch scan + bisection on the IPR/VLP residual,
# mirroring find_operating_rate's bracket [50, 0.99*qo_max] WITHOUT calling it.
def _ipr_pwf(Pe, Pb, J, q):
    qb = J * (Pe - Pb)
    qo_max = qb + J * Pb / 1.8
    if q <= qb:
        return Pe - q / J
    frac = (q - qb) / (qo_max - qb)
    a, b, c = 0.8, 0.2, (frac - 1)
    disc = b * b - 4 * a * c
    if disc < 0:
        return 0.0
    return max((-b + np.sqrt(disc)) / (2 * a) * Pb, 0.0)

def _independent_q_op(Pe, Pb, J, Pwh, depth, tid):
    qb = J * (Pe - Pb)
    qo_max = qb + J * Pb / 1.8
    def res(q):
        return _ipr_pwf(Pe, Pb, J, q) - tubing_performance(Pwh, depth, tid, max(q, 1))
    lo, hi = 50.0, qo_max * 0.99
    if res(lo) * res(hi) > 0:        # no sign change in the bracket -> well dies
        return 0.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if res(lo) * res(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)

_root = _independent_q_op(_FRESH['Pe'], _FRESH['Pb'], _FRESH['J'],
                          _FRESH['Pwh'], _FRESH['depth'], _FRESH['tubing_id'])
expect(report2['q_op'], _root, tol={"abs": 5.0},
       name="fresh well: q_op matches an independent IPR/VLP root solve",
       hint="q_op is the IPR ∩ VLP intersection, not a constant.")


# ── (b3) Independent recompute of ONE tornado swing (fresh well, J +/-30%) ─
_J_lo = find_operating_rate(_FRESH['Pe'], _FRESH['Pb'], _FRESH['J'] * 0.70,
                            _FRESH['Pwh'], _FRESH['depth'], _FRESH['tubing_id'])
_J_hi = find_operating_rate(_FRESH['Pe'], _FRESH['Pb'], _FRESH['J'] * 1.30,
                            _FRESH['Pwh'], _FRESH['depth'], _FRESH['tubing_id'])
_J_swing = max(_J_lo, report2['q_op'], _J_hi) - min(_J_lo, report2['q_op'], _J_hi)
expect(report2['tornado']['J'], _J_swing, tol={"abs": 5.0},
       name="fresh well: tornado swing for J matches an independent recompute",
       hint="tornado[param] = max(triple) - min(triple) over the three rates.")


# ── (c-i) The middle entry of every sensitivity triple is the base q_op ─
_report = nodal_report(BASE_PARAMS)
for _k, _v in _report['sensitivity'].items():
    expect(_v[1], _report['q_op'], tol={"abs": 5.0},
           name="base case is the middle entry of sensitivity[" + _k + "]",
           hint="The unperturbed run sits between the low and high variations.")


# ── (c-ii) Raising J raises the rate (monotone physical response) ───────
expect_true(_report['sensitivity']['J'][2] > _report['sensitivity']['J'][0],
            name="higher J yields a higher operating rate",
            hint="A bigger productivity index pushes more oil for the same drawdown.")


# ── (c-iii) Every swing is non-negative AND the recommendation is honest ─
# Recompute argmax(tornado) independently and assert the reported recommendation
# is exactly the one that lever implies. A canned string fails here.
for _k, _sw in _report['tornado'].items():
    expect_true(_sw >= -1e-9,
                name="tornado swing for " + _k + " is non-negative")

def _expected_rec(tornado):
    mx = max(tornado, key=tornado.get)
    if mx == 'tubing_id':
        return 'upsize tubing'
    if mx == 'J':
        return 'stimulate'
    return 'optimize wellhead/choke'

expect_true(_report['recommendation'] == _expected_rec(_report['tornado']),
            name="base recommendation names the largest-swing lever",
            hint="largest swing == tubing_id -> upsize tubing, == J -> stimulate, else optimize wellhead/choke.")
expect_true(report2['recommendation'] == _expected_rec(report2['tornado']),
            name="fresh recommendation names the largest-swing lever")


# ── (c-iv) You can never produce above absolute open flow ───────────────
expect_true(_report['q_op'] < _report['aof'],
            name="base: q_op < aof")
expect_true(report2['q_op'] < report2['aof'],
            name="fresh: q_op < aof")

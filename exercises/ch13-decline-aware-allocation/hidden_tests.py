import numpy as np
import math
from scipy.optimize import linprog


# ── (a) Independent recompute of the decline at a FRESH month ────────────
# Rebuild qmax_at_month from scratch with a scalar Python loop and math.exp
# (no numpy broadcast, no call into the student's array path) at month = 6,
# a month the visible tests never touched. A hardcoded array cannot match.
_m = 6
_ref_qmax6 = np.array([QI[i] * math.exp(-DM[i] * _m) for i in range(len(QI))])
_stu_qmax6 = np.asarray(qmax_at_month(QI, DM, _m), dtype=float)
expect_true(np.allclose(_stu_qmax6, _ref_qmax6, rtol=1e-5),
            name="qmax_at_month matches a scalar from-scratch decline (month 6)",
            hint="qmax_at_month(qi, dm, m)[i] must equal qi[i]*exp(-dm[i]*m).")


# ── (b) Independent LP solved INSIDE the test for a FRESH month ──────────
# Solve the same allocation at month = 3 with our own linprog call built from
# the decline-adjusted maxes. This never calls optimize_month, so a stub that
# returns a constant total cannot pass. Compare to schedule(...)[3].
def _independent_total(qi, dm, gor, wc, month, max_liquid, max_gas, max_water):
    qmax = qi * np.exp(-dm * month)
    n = len(qi)
    c = -np.ones(n)
    A_ub = np.array([1.0 / (1.0 - wc), gor / 1e6, wc / (1.0 - wc)])
    b_ub = np.array([max_liquid, max_gas, max_water])
    bounds = [(0, q) for q in qmax]
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')
    return float(res.x.sum())

_ref_total3 = _independent_total(QI, DM, GOR, WC, 3,
                                 MAX_LIQUID, MAX_GAS, MAX_WATER)
_sched = np.asarray(schedule(QI, DM, GOR, WC, N_MONTHS,
                             MAX_LIQUID, MAX_GAS, MAX_WATER), dtype=float)
expect(float(_sched[3]), _ref_total3, tol={"abs": 1.0},
       name="month-3 total matches an independent linprog solve",
       hint="Re-optimize at month 3 from the decline-adjusted maxes.")

# optimize_month itself returns a (rates, total) pair consistent with its sum.
_rates3, _tot3 = optimize_month(QI, DM, GOR, WC, 3,
                                MAX_LIQUID, MAX_GAS, MAX_WATER)
expect(_tot3, float(np.asarray(_rates3, dtype=float).sum()), tol={"abs": 1e-6},
       name="optimize_month total equals the sum of its per-well rates")
expect(_tot3, _ref_total3, tol={"abs": 1.0},
       name="optimize_month month-3 total matches the independent solve")


# ── (c) Physical relationships a constant stub cannot fake ───────────────
# 1) The whole schedule is strictly decreasing (wells decline; pie shrinks).
expect_true(bool(np.all(np.diff(_sched) < 0)),
            name="schedule is strictly decreasing month to month",
            hint="Deliverability only falls, so the optimal total only falls.")

# 2) Each month's total can never exceed the field's deliverability that month.
for _mo in range(N_MONTHS):
    _cap = float(qmax_at_month(QI, DM, _mo).sum())
    expect_true(_sched[_mo] <= _cap + 1e-6,
                name=f"month {_mo}: total oil <= summed well deliverability")

# 3) The very first month cannot beat the sum of the initial well maxes.
expect_true(float(_sched[0]) <= float(QI.sum()) + 1e-6,
            name="month-0 total <= sum of initial well maxes")

# 4) DEGENERATE no-decline case: with dm = 0 for every well the deliverability
#    is identical every month, so every monthly total MUST be equal. A
#    'return constant array of declining numbers' stub fails this hard.
_flat = np.asarray(schedule(QI, np.zeros(len(QI)), GOR, WC, N_MONTHS,
                            MAX_LIQUID, MAX_GAS, MAX_WATER), dtype=float)
expect_true(bool(np.allclose(_flat, _flat[0], atol=1e-6)),
            name="zero-decline schedule is flat (all 12 totals equal)",
            hint="If dm=0 the well maxes never change, so the LP answer never changes.")
expect(float(_flat[0]), float(_sched[0]), tol={"abs": 1e-6},
       name="zero-decline month-0 equals the declining-case month-0",
       hint="At month 0 the decline factor is exp(0)=1 either way.")

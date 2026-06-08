import numpy as np

# ── The library pieces and the report all exist ─────────────────────────
expect_true(callable(composite_ipr), name="composite_ipr is available")
expect_true(callable(find_operating_rate), name="find_operating_rate is available")
expect_true(callable(nodal_report), name="nodal_report is a function")

# ── The report dict has every required section ──────────────────────────
_required = {'q_op', 'pwf_op', 'drawdown', 'aof',
             'sensitivity', 'tornado', 'recommendation'}
expect_true(_required.issubset(set(report.keys())),
            name="report has all required sections",
            hint="Return a dict with q_op, pwf_op, drawdown, aof, sensitivity, tornado, recommendation.")

# ── Operating-point magnitude anchors (real numbers from the solution) ──
# Base OML well: find_operating_rate lands at ~4119.9 STB/d.
expect(q_op, 4119.9, tol={"abs": 30.0},
       name="base operating rate q_op ~ 4120 STB/d",
       hint="q_op = find_operating_rate(Pe, Pb, J, Pwh, depth, tubing_id).")

# Composite absolute open flow is exact: 7*1200 + 7*2800/1.8 = 19288.9 STB/d.
expect(aof, 19288.9, tol={"abs": 5.0},
       name="composite absolute open flow aof ~ 19288.9 STB/d",
       hint="aof = J*(Pe - Pb) + J*Pb/1.8.")

# Drawdown is exactly Pe minus the IPR pressure at q_op.
expect(report['drawdown'], BASE_PARAMS['Pe'] - report['pwf_op'], tol={"abs": 1.0},
       name="drawdown = Pe - pwf_op",
       hint="drawdown = BASE_PARAMS['Pe'] - composite_pwf(...).")

# ── Sensitivity structure: every param has a low/base/high triple ───────
expect_true(set(report['sensitivity'].keys()) == {'Pe', 'J', 'Pwh', 'tubing_id'},
            name="sensitivity covers Pe, J, Pwh and tubing_id")
expect_true(all(len(v) == 3 for v in report['sensitivity'].values()),
            name="each parameter has low/base/high rates",
            hint="Store sensitivity[param] = (low_rate, base_rate, high_rate).")

# ── Recommendation is one of the allowed, actionable strings ────────────
expect_true(report['recommendation'] in
            ('upsize tubing', 'stimulate', 'optimize wellhead/choke'),
            name="recommendation is one of the allowed actions")

# A well can never produce above its absolute open flow.
expect_true(q_op < aof,
            name="operating rate stays below absolute open flow (q_op < aof)")

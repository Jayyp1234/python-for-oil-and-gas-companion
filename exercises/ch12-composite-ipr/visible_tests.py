import numpy as np

# Both functions exist and are callable.
expect_true(callable(composite_ipr) and callable(transition_rate),
            name="composite_ipr and transition_rate are functions")

# ── Bubble-point transition rate: qb = J*(Pe - Pb) ──────────────────────
# At Pe=5000, Pb=3600, J=10 -> qb = 10*(5000-3600) = 14000 STB/day.
expect(q_transition, 14000.0, tol={"abs": 1.0},
       name="transition (bubble-point) rate is 14000 STB/day",
       hint="qb = J * (Pe - Pb).")

# ── Absolute open flow (composite AOF) ──────────────────────────────────
# qo_max = qb + J*Pb/1.8 = 14000 + 10*3600/1.8 = 34000 STB/day.
expect(qo_max, 34000.0, tol={"abs": 1.0},
       name="absolute open flow qo_max is 34000 STB/day",
       hint="qo_max = qb + J*Pb/1.8.")

# The rate at Pwf=0 must equal the AOF.
expect(q_at_zero, 34000.0, tol={"abs": 1.0},
       name="rate at Pwf=0 equals the absolute open flow (34000 STB/day)",
       hint="At Pwf=0 the Vogel branch returns qo_max.")

# ── Linear region anchor: 4000 psi is above Pb, so plain Darcy ──────────
# q = J*(Pe - Pwf) = 10*(5000-4000) = 10000 STB/day.
expect(q_above_pb, 10000.0, tol={"abs": 1.0},
       name="rate at Pwf=4000 psi is 10000 STB/day (linear region)",
       hint="Above Pb it is just J*(Pe - Pwf).")

# ── Shape / sanity ──────────────────────────────────────────────────────
expect_true(len(q_curve) == 300,
            name="q_curve has 300 points (one per PWF_CURVE node)")
expect_true(qo_max > q_transition,
            name="AOF exceeds the bubble-point rate",
            hint="The Vogel branch adds J*Pb/1.8 on top of qb.")

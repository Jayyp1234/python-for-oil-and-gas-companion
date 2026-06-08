import numpy as np

# Both functions must exist and be callable.
expect_true(callable(qo_max_from_test) and callable(vogel_ipr),
            name="qo_max_from_test and vogel_ipr are functions")

# ── Absolute open flow back-solved from the test point ──────────────────
# qo_max = 1200 / (1 - 0.2*(2400/4200) - 0.8*(2400/4200)**2) = 1921.57 STB/day
expect(qo_max, 1921.5686, tol={"abs": 0.5},
       name="qo_max ~ 1921.6 STB/day back-solved from the well test",
       hint="qo_max = q_test / (1 - 0.2*r - 0.8*r**2) with r = pwf_test/Pe.")

# ── At Pwf = 0 Vogel returns exactly qo_max ─────────────────────────────
expect(q_at_zero, 1921.5686, tol={"abs": 0.5},
       name="q at Pwf=0 equals qo_max (absolute open flow)",
       hint="With Pwf=0 the ratio is 0, so Vogel gives qo_max*(1-0-0) = qo_max.")

# ── At Pwf = Pe/2 the rate is ~1345 STB/day ─────────────────────────────
expect(q_at_half, 1345.098, tol={"abs": 0.5},
       name="q at Pwf=Pe/2 ~ 1345 STB/day",
       hint="ratio=0.5 -> qo_max*(1 - 0.1 - 0.2) = 0.7*qo_max.")

# ── Curve shape ─────────────────────────────────────────────────────────
expect_true(q_curve is not None and len(q_curve) == 200,
            name="q_curve is the 200-point IPR curve",
            hint="q_curve = vogel_ipr(PE, qo_max, np.linspace(0, PE, 200)).")

# ── Sanity: rate rises as Pwf drops ─────────────────────────────────────
expect_true(q_at_zero > q_at_half > 0,
            name="rate increases as Pwf drops (q_at_zero > q_at_half > 0)")

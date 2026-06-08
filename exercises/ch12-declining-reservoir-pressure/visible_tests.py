import numpy as np

# ── The two functions exist and the driver ran ──────────────────────────
expect_true(callable(stable_operating_rate) and callable(depletion_profile),
            name="stable_operating_rate and depletion_profile are functions")
expect_true(len(rates) == len(PE_VALUES),
            name="rates has one entry per reservoir pressure",
            hint="depletion_profile returns a stable rate for every Pe in PE_VALUES.")

# ── Magnitude anchors at the top and bottom of the decline ──────────────
expect(rate_at_5000, 8137.3, tol={"abs": 60.0},
       name="stable rate ~ 8137 STB/d at Pe = 5000 psi",
       hint="rate_at_5000 = float(rates[0]) -- the highest-rate IPR/TPR crossing.")
expect(rate_at_3000, 3118.8, tol={"abs": 60.0},
       name="stable rate ~ 3119 STB/d at Pe = 3000 psi",
       hint="rate_at_3000 = float(rates[-1]).")

# ── The core lesson: production falls monotonically as the field depletes ─
expect_true(np.all(np.diff(rates) < 0),
            name="production falls monotonically as reservoir depletes",
            hint="Lower Pe -> lower stable operating rate, strictly.")

# ── Still alive at 3000 psi, but much weaker than at 5000 psi ────────────
expect_true(rate_at_5000 > rate_at_3000 > 0,
            name="well still alive at 3000 psi but much weaker than at 5000 psi",
            hint="A positive but smaller rate at low Pe; 0.0 would mean it has died.")

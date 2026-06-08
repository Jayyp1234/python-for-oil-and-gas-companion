import numpy as np

# ── The two functions the student writes exist and are callable ──────────
expect_true(callable(gaslift_operating_rate) and callable(gaslift_economics),
            name="gaslift_operating_rate and gaslift_economics are functions",
            hint="Define both functions at module level so the tests can call them.")

# ── Natural flow: the well just barely flows on its own (~794 STB/d) ─────
# The IPR meets the (un-lifted) Beggs-Brill TPR near 800 STB/d -- the
# Exercise-12.8 well was tuned to sit right on the edge of natural flow.
expect(q_natural, 794.1, tol={"abs": 25.0},
       name="natural-flow operating rate ~ 794 STB/d (gl = 0)",
       hint="gaslift_operating_rate(..., 0.0) root-finds IPR vs the un-lifted TPR.")

# ── Gas lift lifts the rate: ~1372 STB/d at 2000 Mscf/d injection ────────
expect(q_at_2000, 1371.5, tol={"abs": 40.0},
       name="gas-lifted operating rate ~ 1372 STB/d at gl = 2000 Mscf/d",
       hint="A lighter column lowers required Pwf, so the operating point moves right.")

# ── Incremental oil from the heaviest injection level (~577 STB/d) ───────
expect(gain_at_2000, 577.5, tol={"abs": 30.0},
       name="incremental oil at gl = 2000 ~ 577 STB/d",
       hint="gain_at_2000 = q_at_2000 - q_natural.")

# ── Shape: one economics entry per injection level ──────────────────────
expect_true(len(gains) == len(GL_VALUES),
            name="gains has one entry per injection level",
            hint="gaslift_economics returns one dict per gl in gl_values.")

# ── Physics: every injection level adds oil, and more gas adds more ─────
expect_true(np.all(gains > 0),
            name="every injection level adds oil (gains all positive)",
            hint="Each gl reduces the column weight, so q rises above natural flow.")
expect_true(gains[-1] > gains[0],
            name="more gas -> more oil over this range",
            hint="The 2000 Mscf/d gain should exceed the 200 Mscf/d gain.")

import numpy as np

# Functions exist and produce the right shapes.
expect_true(callable(marginal_gain), name="marginal_gain is a function")
expect_true(callable(gas_rate_at_marginal), name="gas_rate_at_marginal is a function")
expect_true(marginals is not None and len(marginals) == len(TEST_RATES),
            name="marginals has one entry per test rate",
            hint="marginals = marginal_gain(TEST_RATES, A_GAIN, B_HALF).")

# ── Magnitude anchors: dq/dG = a*b/(b+G)**2 at the book's test rates ─────
expect(float(marginals[0]), 1.333333, tol={"rel": 1e-4},
       name="marginal gain at G=100 Mscf/d ~ 1.333 STB/Mscf",
       hint="a*b/(b+G)**2 with a=600, b=200, G=100.")
expect(float(marginals[2]), 0.244898, tol={"rel": 1e-4},
       name="marginal gain at G=500 Mscf/d ~ 0.245 STB/Mscf")
expect(float(marginals[3]), 0.083333, tol={"rel": 1e-4},
       name="marginal gain at G=1000 Mscf/d ~ 0.083 STB/Mscf")

# ── Diminishing returns: the marginal curve strictly decreases ──────────
expect_true(np.all(np.diff(np.asarray(marginals, dtype=float)) < 0),
            name="marginal gain strictly decreases with injection (diminishing returns)",
            hint="Each extra Mscf of lift gas buys less oil than the last.")

# ── Threshold solve: where does dq/dG fall to 0.1 STB/Mscf? ─────────────
expect(float(g_threshold), 895.4451, tol={"abs": 0.1},
       name="marginal gain hits 0.1 STB/Mscf at ~895 Mscf/d",
       hint="beyond ~895 Mscf/d each extra Mscf buys < 0.1 STB.")

# The threshold lies between the G=500 and G=1000 test rates, consistent
# with g_threshold ~ 895.
expect_true(float(marginals[3]) < MARGINAL_THRESHOLD < float(marginals[2]),
            name="0.1 STB/Mscf threshold lies between G=500 and G=1000",
            hint="marginals[2] (G=500) > 0.1 > marginals[3] (G=1000).")

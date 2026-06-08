import numpy as np

expect_true(callable(evaluate_facies), name="evaluate_facies is a function")
expect_true({"coal_recall", "gas_recall"} <= set(evaluate_facies(make_facies_with_coal())),
            name="evaluate_facies returns the two recall keys")

# ── Coal -- a distinct rare class -- is caught almost every time ──────────
expect(coal_recall, 1.0, tol={"abs": 0.05},
       name="coal recall ~ 1.0 (a distinct log signature, easy even when rare)",
       hint="Coal's very low density and high resistivity set it apart cleanly.")

# ── Gas sand -- a rare class that OVERLAPS brine sand -- is half-missed ───
expect(gas_recall, 0.5, tol={"abs": 0.1},
       name="gas-sand recall ~ 0.5 (overlap, not rarity, is what hurts)",
       hint="The gas sand still hides inside the brine-sand cloud.")

# ── The headline: rarity is not the problem, overlap is ──────────────────
expect_true(coal_recall > gas_recall,
            name="the distinct rare class beats the overlapping rare class",
            hint="Both are rare; only one overlaps a common neighbour.")

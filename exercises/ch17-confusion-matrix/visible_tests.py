import numpy as np

# ── The helper exists ────────────────────────────────────────────────────
expect_true(callable(most_confused_pair), name="most_confused_pair is a function")

# ── Shape / type: a (true, predicted) pair of facies names ───────────────
expect_true(isinstance(baseline_pair, tuple) and len(baseline_pair) == 2,
            name="returns a (true, pred) name pair",
            hint="Return (FACIES[true_idx], FACIES[pred_idx]) - a 2-tuple.")
expect_true(baseline_pair[0] in FACIES.values() and baseline_pair[1] in FACIES.values(),
            name="both entries are facies names",
            hint="Map the integer indices back through FACIES to get names.")

# ── The diagonal (correct calls) is excluded, so true != pred ────────────
expect_true(baseline_pair[0] != baseline_pair[1],
            name="a confused pair is off-diagonal (true != pred)",
            hint="Zero the diagonal with cm - np.diag(np.diag(cm)) before argmax.")

# ── Concrete values - both models most-confuse Siltstone as Brine Sand ───
# Names are exact strings, so no float tolerance is needed here.
expect_true(baseline_pair == ("Siltstone", "Brine Sand"),
            name="logistic most-confuses siltstone as brine sand",
            hint="The largest off-diagonal cell is true=Siltstone, pred=Brine Sand.")
expect_true(forest_pair == ("Siltstone", "Brine Sand"),
            name="forest most-confuses the same pair")
expect_true(same_pair,
            name="both models trip on the same ambiguous pair",
            hint="same_pair = (baseline_pair == forest_pair).")

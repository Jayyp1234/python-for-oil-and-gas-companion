import numpy as np

# ── The two helpers exist ────────────────────────────────────────────────
expect_true(callable(gas_recall), name="gas_recall is a function")
expect_true(callable(fit_forest), name="fit_forest is a function")

# ── Magnitude anchors from the verified n_estimators=200, SUBSET_SEED=42 run ─
# There are only ~25 true gas feet in the test set, so recall moves in ~0.04
# steps; a generous abs tolerance keeps the anchors honest without masking errors.
expect(recall_full_default, 0.56, tol={"abs": 0.06},
       name="full-data forest catches ~half the gas at threshold 0.5",
       hint="recall = (flagged gas feet) / (all true gas feet).")
expect(recall_full_low, 0.72, tol={"abs": 0.06},
       name="lowering the threshold to 0.2 lifts recall to ~0.72",
       hint="More feet cross a lower probability bar.")
expect(recall_quarter_default, 0.44, tol={"abs": 0.06},
       name="quartering the training data lowers recall to ~0.44",
       hint="Less data -> the rare class is learned less well.")

# ── Bounds: a recall is always in [0, 1] ─────────────────────────────────
expect_true(0.0 <= recall_full_low <= 1.0,
            name="recall_full_low is a valid recall in [0, 1]")

# ── Direction anchors: the lessons of the exercise ──────────────────────
expect_true(recall_full_low > recall_full_default,
            name="threshold lift is positive (a lower bar catches more gas)")
expect_true(threshold_lift > 0 and data_lift >= 0,
            name="threshold_lift > 0 and data_lift >= 0",
            hint="More data is no worse; a lower threshold strictly helps recall.")

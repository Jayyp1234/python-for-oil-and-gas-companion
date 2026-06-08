import numpy as np

# evaluate_three_ways exists and the three scores were unpacked.
expect_true(callable(evaluate_three_ways), name="evaluate_three_ways is a function")
expect_true(isinstance(evald, dict) and {"dishonest", "honest_test", "cv"} <= set(evald),
            name="evald is a dict with 'dishonest', 'honest_test', 'cv'",
            hint="Return {'dishonest': ..., 'honest_test': ..., 'cv': ...}.")

# ── The dishonest (same-data) score is inflated toward ~0.99 ─────────────
# A RandomForest scored on the very rows it trained on almost memorizes them.
expect(dishonest_r2, 0.9886, tol={"abs": 0.01},
       name="same-data score is inflated (~0.99)",
       hint="Fit on the FULL X,y, then r2_score(y, rf.predict(X)) -- same rows.")

# ── The two HONEST numbers both land near ~0.91 ─────────────────────────
expect(honest_test_r2, 0.9099, tol={"abs": 0.02},
       name="held-out test R2 ~ 0.91 -- the honest number",
       hint="Split 25% off, fit a fresh forest on the train side, score the test side.")
expect(cv_r2, 0.9115, tol={"abs": 0.012},
       name="5-fold CV R2 ~ 0.91 agrees with the test",
       hint="cross_val_score(..., cv=KFold(5, shuffle=True, random_state=0)).mean().")

# ── The lesson, as an inequality ────────────────────────────────────────
expect_true(dishonest_r2 > honest_test_r2,
            name="evaluating on training data flatters the model",
            hint="Same-data R2 should be clearly above the held-out test R2.")

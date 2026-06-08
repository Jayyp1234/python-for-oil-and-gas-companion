import numpy as np

expect_true(callable(overfitting_curve), name="overfitting_curve is a function")
expect(len(train_curve), len(DEPTHS), name="train_curve has one R2 per depth (20)")
expect(len(cv_curve), len(DEPTHS), name="cv_curve has one R2 per depth (20)")

# ── A shallow stump underfits both; the deepest tree memorises training ──
expect(train_curve[0], 0.6132, tol={"abs": 0.03},
       name="depth-1 stump underfits (train R2 ~ 0.61)",
       hint="One split cannot capture porosity.")
expect(train_curve[-1], 0.9995, tol={"abs": 0.01},
       name="depth-20 tree memorises the training data (train R2 ~ 1.0)")

# ── Cross-validation tops out well below the training score ──────────────
expect(max(cv_curve), 0.8608, tol={"abs": 0.02},
       name="best cross-val R2 ~ 0.86")

# ── The bias-variance sweet spot ─────────────────────────────────────────
expect(best_depth, 6,
       name="the bias-variance sweet spot is at max_depth = 6",
       hint="best_depth = the depth with the highest cross-validated R2")

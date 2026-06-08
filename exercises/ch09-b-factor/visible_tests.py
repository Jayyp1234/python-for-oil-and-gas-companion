import numpy as np

# Both functions exist.
expect_true(callable(fit_b), name="fit_b is a function")
expect_true(callable(classify_b), name="classify_b is a function")

# The fitted b-factor for OD-001 is physical: strictly inside (0, 1).
expect_true(0.0 < b_od001 < 1.0,
            name="OD-001 b-factor lies in (0, 1)",
            hint="The curve_fit bounds keep b in (0, 1) so the EUR integral converges.")

# classify_b returns the right bucket for representative sample b-values.
expect(classify_b(0.0), "exponential-like", name="b=0.0 -> exponential-like")
expect(classify_b(0.5), "typical conventional", name="b=0.5 -> typical conventional")
expect(classify_b(0.8), "hyperbolic/unconventional",
       name="b=0.8 -> hyperbolic/unconventional")
expect(classify_b(1.2), "invalid: EUR diverges", name="b=1.2 -> invalid: EUR diverges")

# verdict is exactly classify_b applied to the OD-001 fit.
expect(verdict, classify_b(b_od001),
       name="verdict == classify_b(b_od001)")

import numpy as np

# Both functions exist and are callable.
expect_true(callable(fit_fetkovich) and callable(fetkovich_ipr),
            name="fit_fetkovich and fetkovich_ipr are both defined")

# ── Deliverability exponent: the slope of the log-log line ───────────────
expect(n_fit, 1.04968, tol={"abs": 0.01},
       name="deliverability exponent n ~ 1.05 from the log-log slope",
       hint="n is the slope of log10(q) vs log10(Pe**2 - Pwf**2); expect 0.5 to 1.0+.")
expect_true(0.5 <= n_fit <= 1.2,
            name="deliverability exponent in physical band (0.5 to 1.2)")

# ── Deliverability coefficient: from the intercept ──────────────────────
expect(C_fit, 8.6648e-5, tol={"rel": 1e-2},
       name="deliverability coefficient C ~ 8.66e-5",
       hint="C = 10**intercept, where intercept = log10(C).")

# ── Absolute Open Flow: fetkovich rate at Pwf = 0 ───────────────────────
expect(aof, 2838.02, tol={"abs": 10.0},
       name="AOF (rate at Pwf=0) ~ 2838 STB/day",
       hint="aof = fetkovich_ipr(PE, C, n, [0.0])[0].")

# ── Fit quality: the fitted IPR reproduces the test points ──────────────
expect_true(abs(q_fitted[0] - RATES[0]) < 60.0,
            name="fit reproduces the first test point within tolerance",
            hint="q_fitted = fetkovich_ipr(PE, C, n, PWF) should track RATES.")

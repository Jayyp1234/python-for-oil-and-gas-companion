import numpy as np

# deliverability exists and returns a dict with the expected keys.
expect_true(callable(deliverability), name="deliverability is a function")
expect_true(isinstance(dd, dict), name="deliverability returns a dict")
for _k in ("C", "n", "A", "B", "AOF_bp", "AOF_forch"):
    expect_true(_k in dd, name=f"result dict has key '{_k}'",
                hint="Return dict(C=..., n=..., A=..., B=..., AOF_bp=..., AOF_forch=...).")

# ── Backpressure fit: exponent and coefficient ──────────────────────────
# The shut-in (0, 3200) row MUST be dropped before the log fit.
expect(n_exp, 0.7439, tol={"abs": 0.01},
       name="deliverability exponent n ~ 0.744",
       hint="Fit log10(q) vs log10(Pe^2 - Pwf^2); n is the slope. Drop the (0, Pe) row.")
expect(dd["C"], 0.05431, tol={"rel": 5e-3},
       name="deliverability coefficient C ~ 0.0543",
       hint="C = 10**intercept of the log10 polyfit.")

# n must fall in the physically valid band for a backpressure test.
expect_true(0.5 <= n_exp <= 1.0,
            name="n is in the valid range [0.5, 1.0]",
            hint="n below 0.5 or above 1.0 usually means non-stabilized test data.")

# ── Forchheimer coefficients ────────────────────────────────────────────
expect(dd["A"], 512.5, tol={"rel": 1e-2},
       name="Forchheimer A (laminar) ~ 512.5 psi^2/(Mscf/d)",
       hint="A is the intercept of (Pe^2 - Pwf^2)/q vs q.")
expect(dd["B"], 0.08475, tol={"rel": 1e-2},
       name="Forchheimer B (turbulent) ~ 0.0847 psi^2/(Mscf/d)^2",
       hint="B is the slope of (Pe^2 - Pwf^2)/q vs q.")

# ── AOF from both methods (field-realistic magnitudes, Mscf/d) ───────────
expect(aof_bp, 8916.0, tol={"abs": 50.0},
       name="backpressure AOF ~ 8916 Mscf/d",
       hint="AOF_bp = C*(Pe^2 - 14.7^2)^n.")
expect(aof_forch, 8377.0, tol={"abs": 50.0},
       name="Forchheimer AOF ~ 8377 Mscf/d",
       hint="AOF_forch is the positive root of B*q^2 + A*q - (Pe^2 - 14.7^2) = 0.")

# Forchheimer is the more conservative (lower) AOF -- it charges for turbulence.
expect_true(aof_forch < aof_bp,
            name="Forchheimer AOF is lower than backpressure AOF (turbulent loss)")

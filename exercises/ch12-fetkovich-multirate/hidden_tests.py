import numpy as np


# ── Anti-hardcode #1: noise-free recovery of KNOWN generating parameters ──
# Build synthetic test data from a KNOWN (C_true, n_true) with no noise. A
# correct log-log fit must recover those exact parameters; a hardcoded C/n
# (e.g. the book's 8.66e-5 / 1.05) fails this instantly.
_C_true = 1.2e-4
_n_true = 0.85
_Pe2 = 4000.0
_pwf2 = np.array([3400.0, 2800.0, 2000.0, 900.0])
_rates2 = _C_true * (_Pe2**2 - _pwf2**2)**_n_true   # exact, noise-free

_C2, _n2 = fit_fetkovich(_Pe2, _rates2, _pwf2)
expect(_n2, _n_true, tol={"rel": 1e-4},
       name="fit recovers the exact generating exponent n from noise-free data",
       hint="A genuine log-log slope fit reproduces the true n; a constant cannot.")
expect(_C2, _C_true, tol={"rel": 1e-3},
       name="fit recovers the exact generating coefficient C from noise-free data",
       hint="C = 10**intercept must match the value used to build the data.")

# ── Anti-hardcode #2: independent recompute on the BOOK data ─────────────
# Reproduce C_fit, n_fit and aof from scratch WITHOUT calling fit_fetkovich.
_x = np.log10(PE**2 - PWF**2)
_y = np.log10(RATES)
_n_ref, _logC_ref = np.polyfit(_x, _y, 1)
expect(n_fit, _n_ref, tol={"rel": 1e-6},
       name="n_fit matches an independent polyfit on the book data")
expect(C_fit, 10**_logC_ref, tol={"rel": 1e-6},
       name="C_fit matches an independent intercept computation")
# Independent AOF = C * (Pe**2)**n  evaluated at Pwf = 0.
expect(aof, (10**_logC_ref) * (PE**2)**_n_ref, tol={"rel": 1e-6},
       name="AOF matches an independent closed-form evaluation at Pwf=0")

# ── Physical-relationship anchors on the fitted IPR ─────────────────────
_C_fit, _n_fit = fit_fetkovich(PE, RATES, PWF)

# 1) The IPR is monotonically DECREASING in Pwf over [0, Pe): more drawdown
#    (lower Pwf) means more rate.
_pwf_grid = np.linspace(0.0, PE, 30)
_q_grid = fetkovich_ipr(PE, _C_fit, _n_fit, _pwf_grid)
expect_true(np.all(np.diff(_q_grid) <= 1e-9),
            name="rate decreases monotonically as Pwf rises (downward IPR)",
            hint="Raising Pwf shrinks (Pe**2 - Pwf**2), so q falls.")

# 2) At Pwf = Pe the rate is exactly 0 (no drawdown, no flow).
_q_at_pe = float(fetkovich_ipr(PE, _C_fit, _n_fit, [PE])[0])
expect(_q_at_pe, 0.0, tol={"abs": 1e-6},
       name="rate is zero when Pwf equals reservoir pressure (no drawdown)")

# 3) The AOF (Pwf = 0) is the MAXIMUM of the curve over [0, Pe].
expect_true(aof >= np.max(_q_grid) - 1e-6,
            name="AOF at Pwf=0 is the maximum deliverable rate",
            hint="The whole IPR sits at or below the rate at Pwf=0.")

# 4) The reported aof is genuinely fetkovich_ipr evaluated at Pwf = 0.
expect(aof, float(fetkovich_ipr(PE, _C_fit, _n_fit, [0.0])[0]), tol={"rel": 1e-9},
       name="reported AOF equals fetkovich_ipr(PE, C, n, [0.0])[0]")

import numpy as np
from scipy.optimize import curve_fit


# ── Independent recompute of the OD-001 b-factor (defeats hardcoding) ─────
# Re-run the same hyperbolic fit here; the user's b_od001 must match it.
def _arps_hyp(t, qi, Di, b):
    return qi / (1.0 + b * Di * t) ** (1.0 / b)

_t = np.arange(len(Q12), dtype=float)
_q = np.asarray(Q12, dtype=float)
_popt, _ = curve_fit(_arps_hyp, _t, _q, p0=[2000.0, 0.1, 0.5],
                     bounds=([0.0, 0.0, 1e-6], [1e5, 5.0, 1.0]), maxfev=10000)
_b_ref = float(_popt[2])
expect(b_od001, _b_ref, tol={"rel": 0.05},
       name="b_od001 matches an independent hyperbolic curve_fit")
expect_true(0.0 < _b_ref < 1.0, name="independent OD-001 b is in (0, 1)")

# verdict is consistent with that independently recomputed b.
expect(verdict, classify_b(_b_ref),
       name="verdict agrees with the independent fit's classification")


# ── classify_b: full bucket coverage incl. exact boundary values ─────────
# Boundaries are half-open: [0, 0.3) / [0.3, 0.7) / [0.7, 1.0) / [1.0, inf).
_cases = [
    (0.0, "exponential-like"),
    (0.15, "exponential-like"),
    (0.29, "exponential-like"),
    (0.3, "typical conventional"),
    (0.45, "typical conventional"),
    (0.69, "typical conventional"),
    (0.7, "hyperbolic/unconventional"),
    (0.85, "hyperbolic/unconventional"),
    (0.99, "hyperbolic/unconventional"),
    (1.0, "invalid: EUR diverges"),
    (1.2, "invalid: EUR diverges"),
    (2.5, "invalid: EUR diverges"),
]
for _b, _want in _cases:
    expect(classify_b(_b), _want, name=f"classify_b({_b}) -> {_want}")


# ── fit_b recovers a KNOWN b from noise-free synthetic data (anchor) ──────
# Generate an exact hyperbolic well with a planted b=0.65 and confirm the
# fit recovers it to <5%. This anchors fit_b to the physics, not to Q12.
_qi_true, _Di_true, _b_true = 2400.0, 0.18, 0.65
_t_syn = np.arange(0, 18, dtype=float)
_q_syn = _arps_hyp(_t_syn, _qi_true, _Di_true, _b_true)
_b_fit = fit_b(_t_syn, _q_syn)
expect(_b_fit, _b_true, tol={"rel": 0.05},
       name="fit_b recovers the planted b=0.65 from noise-free data",
       hint="A clean hyperbolic series should fit back to its true b.")
expect(classify_b(_b_fit), "typical conventional",
       name="recovered b=0.65 classifies as typical conventional")


# ── Physical-relationship anchor: flatter decline -> larger fitted b ──────
# Two synthetic wells, same qi/Di, different planted b. The well built with
# the larger b must fit back to the larger b (b tracks decline curvature).
_t2 = np.arange(0, 24, dtype=float)
_q_low = _arps_hyp(_t2, 2000.0, 0.20, 0.2)
_q_high = _arps_hyp(_t2, 2000.0, 0.20, 0.9)
_b_low_fit = fit_b(_t2, _q_low)
_b_high_fit = fit_b(_t2, _q_high)
expect_true(_b_high_fit > _b_low_fit,
            name="larger planted b -> larger fitted b (flatter tail)",
            hint="b controls how fast the decline decelerates; bigger b = flatter.")

import numpy as np


# ── (a) FRESH SEEDS the visible tests never used ────────────────────────
# The underlying NPHI noise differs at seed 7 / 11, so a hardcoded constant
# from the seed-3 anchors cannot satisfy the relationship below.
_rs7 = flatline_recall_rolling(7)
_iso7 = flatline_recall_isoforest(7)

# ── (b) RELATIONSHIP INVARIANT -- the whole lesson, on fresh data ───────
# The contextual detector beats the magnitude detector by a wide margin on
# every verified seed (rolling in [0.75, 0.81], iso in [0.0, 0.19]).
expect_true(_rs7 - _iso7 >= 0.5,
            name="rolling-std beats IsolationForest by a wide margin on fresh data",
            hint="the flatline is contextual: the forest cannot isolate a normal-valued point")
expect_true(flatline_recall_rolling(11) >= 0.6,
            name="contextual detector reliably catches the flatline (fresh seed 11)",
            hint="a stuck curve has near-zero rolling variation")
expect_true(flatline_recall_isoforest(11) <= 0.3,
            name="magnitude detector reliably misses the contextual anomaly (fresh seed 11)",
            hint="every flatlined point sits at a perfectly normal magnitude")

# ── (c) INDEPENDENT RECOMPUTE of the rolling-std recall, fresh seed 23 ───
# Rebuild the flatlined well by hand and compute the trailing rolling std with
# a plain numpy loop (NOT pandas .rolling). Threshold at STD_THRESH, score
# recall against a hand-built mask, and compare to the student's function.
# A "return <constant>" cannot match this.
def _independent_rolling_recall(seed=23):
    _depth, _df, _ = make_well_with_bad_data(seed)
    nphi = _df["NPHI"].values.copy()
    nphi[FLAT_START:FLAT_START + FLAT_LEN] = nphi[FLAT_START]   # inject the flatline
    mask = np.zeros(nphi.size, bool)
    mask[FLAT_START:FLAT_START + FLAT_LEN] = True
    flagged = np.zeros(nphi.size, bool)
    for i in range(nphi.size):
        if i >= WINDOW - 1:                                    # trailing window
            win = nphi[i - WINDOW + 1:i + 1]
            if win.std(ddof=1) < STD_THRESH:                   # ddof=1 == pandas default
                flagged[i] = True
    return float((flagged & mask).sum() / mask.sum())

_ref23 = _independent_rolling_recall(23)
expect(flatline_recall_rolling(23), _ref23, tol={"abs": 1e-6},
       name="rolling-std recall matches an independent from-scratch recompute (seed 23)",
       hint="the function must report a genuine rolling-std recall, not a fixed number")

# ── (d) WINDOW RESPONSE -- the lock a constant cannot fake ──────────────
# Because the flatline is constant, the recall is the same on every seed (0.75),
# so fresh seeds alone cannot defeat a hardcoded number. The WINDOW length CAN:
# a short rolling window resolves a short flatline far better than a long one.
# A "return <constant>" ignores `window` and fails this monotone response.
expect_true(flatline_recall_rolling(3, window=3) > flatline_recall_rolling(3, window=10) + 0.3,
            name="a shorter rolling window catches more of the flatline (window response)",
            hint="a genuine rolling-std detector depends on window length; a constant does not")
expect_true(flatline_recall_rolling(3, window=4) > flatline_recall_rolling(3, window=8),
            name="rolling recall decreases monotonically with window length")

# ── (e) Sanity: a recall is a fraction in [0, 1] ────────────────────────
expect_true(0.0 <= flatline_recall_rollingstd <= 1.0,
            name="reported recall is a valid fraction in [0, 1]")

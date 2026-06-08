import numpy as np


# ── Independent recompute WITHOUT pandas -------------------------------------
# Re-implement the rolling-band detector with a pure-numpy sliding window
# (ddof=1 to match pandas' default std). The warm-up region (first window-1
# points) is NaN in pandas and therefore never flagged, so we skip it.
# A solution that "return <hardcoded constant>" cannot survive fresh combos.
def _numpy_count(series, window, sigma):
    s = np.asarray(series, dtype=float)
    n = len(s)
    flags = 0
    for i in range(n):
        if i < window - 1:
            continue  # incomplete window -> NaN -> not flagged
        w = s[i - window + 1:i + 1]
        m = w.mean()
        sd = w.std(ddof=1)           # sample std, matches pandas .std()
        if s[i] < m - sigma * sd or s[i] > m + sigma * sd:
            flags += 1
    return flags


# (a) FRESH combinations the visible tests never used.
#     count_flags(SERIES, 30, 2.5) == 12 and count_flags(SERIES, 60, 3.0) == 7.
#     Verified independently against the pure-numpy recompute below.
expect(count_flags(SERIES, 30, 2.5), _numpy_count(SERIES, 30, 2.5),
       name="fresh (30, 2.5): student count matches independent numpy recompute",
       hint="Rolling std defaults to sample std (ddof=1); warm-up NaNs aren't flagged.")
expect(count_flags(SERIES, 30, 2.5), 12,
       name="fresh (30, 2.5) flags exactly 12 points")
expect(count_flags(SERIES, 60, 3.0), _numpy_count(SERIES, 60, 3.0),
       name="fresh (60, 3.0): student count matches independent numpy recompute")
expect(count_flags(SERIES, 60, 3.0), 7,
       name="fresh (60, 3.0) flags exactly 7 points")

# (b) PHYSICAL RELATIONSHIP -- monotonicity in sigma for every fixed window.
#     Widening the band can only ever DROP flags, never add them. Verified
#     true for all four windows. A fabricated count breaks this ordering.
for w in WINDOWS:
    counts = [count_flags(SERIES, w, sg) for sg in SIGMAS]
    expect_true(all(counts[i] >= counts[i + 1] for i in range(len(counts) - 1)),
                name=f"window={w}: flag count is non-increasing as sigma grows 1.5->3.0",
                hint="A wider band cannot flag MORE points than a tighter one.")

# (c) The injected fault must dominate detections at the chapter combo, and an
#     absurdly wide band must flag nothing.
_tp, _fp = tp_fp(SERIES, 14, 2.0, TRUE_ANOMALY_START)
expect(_tp, 7, name="recompute 14/2.0 true positives == 7")
expect(_fp, 8, name="recompute 14/2.0 false positives == 8")
expect_true(_tp >= 7,
            name="the injected fault region accounts for at least 7 detections")
expect(count_flags(SERIES, 14, 100.0), 0,
       name="sigma=100 (absurdly wide band) flags nothing",
       hint="No real datum sits 100 sample-std away from its rolling mean.")

# ── tp/fp partition holds for a fresh combo too -----------------------------
_tp2, _fp2 = tp_fp(SERIES, 30, 2.5, TRUE_ANOMALY_START)
expect_true(_tp2 + _fp2 == count_flags(SERIES, 30, 2.5),
            name="fresh (30, 2.5): tp + fp equals total flag count (partition)")

# ── Determinism: the embedded series is the exact seed-42 chapter series ----
# Re-build it from scratch and confirm length + a couple of known endpoints,
# so a tampered series can't quietly shift the anchors.
_rebuilt = build_series()
expect_true(len(_rebuilt) == DAYS and len(SERIES) == DAYS,
            name="series length is 365 (full year)")
expect(float(_rebuilt[0]), 1215.0, tol={"abs": 1.0},
       name="seed-42 series starts at ~1215 STB/d")
expect_true(np.array_equal(np.asarray(SERIES, dtype=float),
                           np.asarray(_rebuilt, dtype=float)),
            name="embedded SERIES matches a fresh seed-42 rebuild (determinism)")

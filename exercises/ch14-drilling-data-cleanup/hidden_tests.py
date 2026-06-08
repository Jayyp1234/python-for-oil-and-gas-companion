import numpy as np
import pandas as pd


# ── (a) FRESH input the visible tests never used ─────────────────────────
# A tiny 10-row log with hand-known activity. Exactly 4 rows pass all three
# thresholds; three edge rows fail on EXACTLY one channel via strict > :
#   row idx 2 -> ROP = 0      (fails ROP, others pass)
#   row idx 3 -> WOB = 5.0    (fails because 5.0 > 5 is False -- proves strict >)
#   row idx 4 -> RPM = 30     (fails because 30 > 30 is False -- proves strict >)
# A "return a constant" solution cannot reproduce these counts.
_fresh = pd.DataFrame({
    "Depth (ft)":  [100.0, 101.0, 102.0, 103.0, 104.0, 105.0, 106.0, 107.0, 108.0, 109.0],
    "ROP (ft/hr)": [ 50.0,  60.0,   0.0,  45.0,  30.0,  10.0,   5.0,  80.0,  12.0,  90.0],
    "WOB (klbf)":  [ 20.0,  18.0,  25.0,   5.0,  15.0,  22.0,   2.0,  19.0,   2.0,   8.0],
    "RPM":         [  120,   100,   140,   110,    30,   150,    25,    90,    20,    20],
})

_fresh_active = filter_active_drilling(_fresh)
expect(len(_fresh_active), 4,
       name="fresh log: exactly 4 of 10 rows are active drilling",
       hint="Rows 0, 1, 5, 7 clear all three; the WOB=5.0 / RPM=30 edges must fail (strict >).")
expect(active_fraction(_fresh), 40.0, tol={"abs": 0.01},
       name="fresh log: active_fraction == 40.0%")

# Boundary proof: the row with WOB exactly 5.0 and the row with RPM exactly 30
# must BOTH be excluded -- this fails any solution that used >= .
expect_true((_fresh_active["WOB (klbf)"] > 5).all() and (_fresh_active["RPM"] > 30).all(),
            name="rows sitting exactly at a threshold are excluded (strict >, not >=)")

# ── (b) Independent recompute on raw_log WITHOUT calling the student fn ───
_ref = raw_log[
    (raw_log["ROP (ft/hr)"] > 0)
    & (raw_log["WOB (klbf)"] > 5)
    & (raw_log["RPM"] > 30)
]
expect(n_active, len(_ref),
       name="n_active matches an independent boolean-mask recompute")
expect_true(
    active_df.reset_index(drop=True).equals(_ref.reset_index(drop=True)),
    name="active_df is exactly the independently masked DataFrame",
    hint="Same rows, same order -- filter_active_drilling should just apply the mask.")

# ── (c) Hardcode-defeat: a stricter rop_min must strictly drop the count ──
# With rop_min=10.0 the active-drilling block loses its low-ROP rows, so the
# active count must fall BELOW the default 180. A fixed return cannot do this.
_strict = filter_active_drilling(raw_log, rop_min=10.0)
expect_true(len(_strict) < n_active,
            name="rop_min=10.0 strictly reduces the active count vs the default",
            hint="The keyword threshold must actually be used inside the mask.")
# active_fraction must forward **kw the same way.
expect(active_fraction(raw_log, rop_min=10.0),
       100.0 * len(_strict) / len(raw_log), tol={"abs": 0.01},
       name="active_fraction forwards **kw to filter_active_drilling")

# Independent recompute of the stricter mask.
_ref_strict = raw_log[
    (raw_log["ROP (ft/hr)"] > 10.0)
    & (raw_log["WOB (klbf)"] > 5)
    & (raw_log["RPM"] > 30)
]
expect(len(_strict), len(_ref_strict),
       name="rop_min=10.0 count matches an independent recompute")

# ── Relationship: raising any threshold can only shrink the result ───────
# Monotonic in each threshold -- a basic property of a conjunctive filter.
expect_true(len(filter_active_drilling(raw_log, wob_min=10.0)) <= n_active,
            name="raising wob_min cannot increase the active count")
expect_true(len(filter_active_drilling(raw_log, rpm_min=80.0)) <= n_active,
            name="raising rpm_min cannot increase the active count")

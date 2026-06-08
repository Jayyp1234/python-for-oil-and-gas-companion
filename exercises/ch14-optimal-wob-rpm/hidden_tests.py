import numpy as np
import pandas as pd


# ── (a) Independent argmax on the SAME interval, WITHOUT optimal_wob_rpm ──
# Re-bin the same data with identical edges, group by both bins, take the mean
# ROP, and find the argmax cell from scratch. The student's reported optimum
# must match this independent mining result -- a hardcoded corner cannot fake
# the actual numeric maximum.
def _independent_optimum(df, wob_bins=WOB_BINS, rpm_bins=RPM_BINS):
    wb = pd.cut(df["WOB"], bins=wob_bins)
    rb = pd.cut(df["RPM"], bins=rpm_bins)
    means = df["ROP"].groupby([wb, rb], observed=True).mean()
    idx = means.idxmax()              # (WOB interval, RPM interval)
    return idx[0], idx[1], float(means.max())

_ind_wob, _ind_rpm, _ind_rop = _independent_optimum(interval)
_s_wob, _s_rpm, _s_rop = optimal_wob_rpm(interval)

expect(int(_s_wob.left), int(_ind_wob.left),
       name="student WOB-bin left edge matches independent argmax")
expect(int(_s_wob.right), int(_ind_wob.right),
       name="student WOB-bin right edge matches independent argmax")
expect(int(_s_rpm.left), int(_ind_rpm.left),
       name="student RPM-bin left edge matches independent argmax")
expect(int(_s_rpm.right), int(_ind_rpm.right),
       name="student RPM-bin right edge matches independent argmax")
expect(_s_rop, _ind_rop, tol={"rel": 1e-6},
       name="student best_rop matches the independent maximum mean ROP",
       hint="Read the optimum off the binned means; do not hardcode.")

# ── (b) FRESH interval whose optimum is NOT the (40,45] corner ───────────
# Build a different formation (seed 21) where ROP peaks at WOB ~ 20, so the
# winning WOB bin must move off the high-WOB corner. A solution that returns the
# hardcoded (40,45]/(160,180] corner fails here.
def _make_flipped_interval():
    np.random.seed(21)
    n = 2000
    WOB = np.random.uniform(10, 45, n)
    RPM = np.random.uniform(60, 180, n)
    ROP = (40 + 0.15 * RPM
           - 0.05 * (WOB - 20) ** 2 - 0.0008 * (RPM - 150) ** 2
           + np.random.normal(0, 3, n))
    return pd.DataFrame({"WOB": WOB, "RPM": RPM, "ROP": ROP})

_flip = _make_flipped_interval()
_f_wob, _f_rpm, _f_rop = optimal_wob_rpm(_flip)
_fi_wob, _fi_rpm, _fi_rop = _independent_optimum(_flip)

expect(int(_f_wob.left), int(_fi_wob.left),
       name="flipped interval: student WOB-bin matches independent argmax (left)")
expect(int(_f_wob.right), int(_fi_wob.right),
       name="flipped interval: student WOB-bin matches independent argmax (right)")
expect(int(_f_rpm.left), int(_fi_rpm.left),
       name="flipped interval: student RPM-bin matches independent argmax (left)")
expect(int(_f_rpm.right), int(_fi_rpm.right),
       name="flipped interval: student RPM-bin matches independent argmax (right)")
expect(_f_rop, _fi_rop, tol={"rel": 1e-6},
       name="flipped interval: student best_rop matches independent maximum")

# The winning WOB bin really did move off the high-WOB corner of the visible set.
expect_true(int(_f_wob.right) < 45,
            name="flipped interval optimum is NOT the hardcoded (40,45] corner",
            hint="This formation peaks at WOB ~ 20; mine the grid, do not assume.")

# ── (c) Physical-relationship anchors ────────────────────────────────────
# Every cell mean must lie within the raw data's [min, max] ROP, and the optimal
# cell mean must beat the global mean ROP (the sweet spot is above average).
_g = rop_grid(interval)
_vals = _g.values[~np.isnan(_g.values)]
_lo, _hi = float(interval["ROP"].min()), float(interval["ROP"].max())

expect_true(_vals.min() >= _lo - 1e-9 and _vals.max() <= _hi + 1e-9,
            name="every grid cell mean lies within [ROP.min, ROP.max]",
            hint="A mean of a subset can never exceed the data's own range.")
expect_true(_s_rop > float(interval["ROP"].mean()),
            name="optimal-cell mean ROP exceeds the global mean ROP",
            hint="The sweet spot drills faster than the field-wide average.")

# The grid is the full WOB x RPM table (7 WOB bins x 6 RPM bins).
expect(_g.shape[0], 7, name="grid has 7 WOB-bin rows")
expect(_g.shape[1], 6, name="grid has 6 RPM-bin columns")

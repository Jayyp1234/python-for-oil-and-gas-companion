import numpy as np
import pandas as pd


# ── (a) FRESH-SLICE recompute WITHOUT calling the student function ───────
# Take a known 30-sample window of well.Torque whose right edge sits deep
# inside the stick-slip zone, and recompute the CV from scratch. pandas'
# rolling(window=30) at label i uses torque[i-29 : i+1] with ddof=1.
i_test = 260
sl = well["Torque"].values[i_test - 29: i_test + 1]
cv_manual = float(np.std(sl, ddof=1) / np.mean(sl))   # std/mean, ddof=1
expected_sev = min(cv_manual, 1.0)                    # clip [0, 1]
expect(float(severity.values[i_test]), expected_sev, tol={"abs": 1e-6},
       name="severity at index 260 matches an independent CV recompute",
       hint="severity[i] = min(std(torque[i-29:i+1], ddof=1)/mean(...), 1).")

# ── (b) DEGENERATE series: constant torque -> zero CV -> zero severity ───
const_series = pd.Series(np.full(200, 5000.0))
sev_const = stick_slip_severity(const_series)
expect_true(np.allclose(sev_const.dropna().values, 0.0, atol=1e-12),
            name="constant torque gives zero severity (std=0 -> CV=0)",
            hint="A perfectly steady torque has no variation, so CV = 0.")
expect_true(sev_const.dropna().shape[0] > 0,
            name="constant series still produces filled (non-NaN) windows")

# ── (b) WILDLY oscillating series: raw CV > 1 -> severity clips to 1.0 ───
# Alternating 10 / 9990 has mean ~5000 and std ~5000, so the raw CV exceeds
# 1.0 and the clip must pull it back to exactly 1.0.
wild = pd.Series(np.tile([10.0, 9990.0], 100))
raw_cv = (wild.rolling(30).std() / wild.rolling(30).mean())
expect_true(np.nanmax(raw_cv.values) > 1.0,
            name="oscillating series genuinely has raw CV > 1 (so clipping matters)")
sev_wild = stick_slip_severity(wild)
expect_true(np.allclose(sev_wild.dropna().values, 1.0, atol=1e-9),
            name="raw CV > 1 is clipped to severity == 1.0",
            hint="Without .clip(0, 1) this would exceed 1.")

# ── (c) PHYSICAL RELATIONSHIP: scale-invariance (defeats hardcoding) ─────
# Severity is std/mean, so it is dimensionless. Doubling every torque reading
# scales std and mean equally and must leave severity unchanged to machine
# precision. A 'return <constant>' or a raw-std implementation fails this.
sev_2x = stick_slip_severity(well["Torque"] * 2.0)
expect_true(np.nanmax(np.abs(severity.values - sev_2x.values)) < 1e-9,
            name="severity is scale-invariant (x2 torque -> identical severity)",
            hint="CV = std/mean cancels the scale; raw std would not.")

# ── (c) PHYSICAL RELATIONSHIP: the zone is genuinely worse ──────────────
# Mean severity inside the injected zone (8400-8800 ft) must strictly exceed
# the mean severity in the calm rock outside it.
depth = well["Depth"].values
in_zone = (depth >= 8400) & (depth <= 8800)
sev_vals = severity.values
mean_in = np.nanmean(sev_vals[in_zone])
mean_out = np.nanmean(sev_vals[~in_zone])
expect_true(mean_in > mean_out,
            name="severity in the stick-slip zone exceeds the calm rock",
            hint="The 8400-8800 ft zone has violent torque swings.")
expect_true(mean_in > 5 * mean_out,
            name="the zone is dramatically (>5x) more severe than calm rock")

# ── (c) PHYSICAL RELATIONSHIP: constant ROP -> zero ROP penalty ─────────
# Build a brand-new well whose ROP is identical everywhere but whose torque
# still varies (so both the severe and mild buckets are non-empty). With a
# flat ROP, rop_severe == rop_mild, so reduction_pct must be exactly 0.
np.random.seed(7)
n2 = 400
d2 = np.linspace(10000, 11000, n2)
t2 = 5000 + np.random.normal(0, 100, n2)
zz = (d2 >= 10300) & (d2 <= 10600)
t2[zz] = 5000 + 3000 * np.sin(np.linspace(0, 60, zz.sum()))
flat = pd.DataFrame({"Depth": d2, "Torque": t2,
                     "ROP": np.full(n2, 30.0), "RPM": np.full(n2, 100.0)})
flat_red = rop_reduction(flat)
expect_true(flat_red["rop_severe"] is not None and flat_red["rop_mild"] is not None,
            name="flat-ROP well still populates both severity buckets")
expect(flat_red["reduction_pct"], 0.0, tol={"abs": 1e-9},
       name="identical ROP everywhere -> zero ROP reduction",
       hint="reduction_pct = 100*(1 - rop_severe/rop_mild); equal means 0.")

# ── (c) PHYSICAL RELATIONSHIP: a higher threshold isolates the worst rock ─
# Raising the severity_threshold keeps only the most violent rows in the
# severe bucket, which drill no faster than a looser threshold's severe set.
red_low = rop_reduction(well, severity_threshold=0.1)
red_high = rop_reduction(well, severity_threshold=0.35)
expect_true(red_high["rop_severe"] <= red_low["rop_severe"] + 1e-9,
            name="a stricter severity threshold isolates equally-or-slower rock",
            hint="The worst rows are a subset of the merely-severe rows.")

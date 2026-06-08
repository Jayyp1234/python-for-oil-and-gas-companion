import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import IsolationForest

# NOTE (anti-hardcode design): the faults in make_well_with_bad_data are injected
# at FIXED indices/depths, so recall/precision are seed-INDEPENDENT at a given
# contamination -- a fresh well seed is NOT a usable anti-hardcode lever. Instead
# we (a) call with a DIFFERENT, FINER contamination grid the visible test never
# used, (b) independently recompute recall at one setting from scratch, and
# (c) assert the monotonic recall/precision relationships the exercise teaches.


# ── (a) FRESH INPUT: a finer 4-element grid the visible test never used ──
# A hardcoded 5-element list cannot match a 4-element fresh-grid result.
_fine = (0.03, 0.06, 0.09, 0.12)
_fr, _fp, _fs = qc_sensitivity(seed=3, contaminations=_fine, target_recall=0.95)
expect_true(len(_fr) == 4 and len(_fp) == 4,
            name="fresh finer grid returns 4 recalls and 4 precisions",
            hint="recalls/precisions must track the contaminations argument, not a hardcoded list.")
expect(_fr[0], 0.381, tol={"abs": 0.03},
       name="fresh grid: recall at c=0.03 (~0.38)")
expect(_fr[2], 1.0, tol={"abs": 1e-9},
       name="fresh grid: recall at c=0.09 reaches 1.0")
expect(_fs, 0.09, tol={"abs": 1e-9},
       name="fresh grid: gentlest c reaching recall>=0.95 is 0.09",
       hint="On (0.03,0.06,0.09,0.12) with target 0.95, the first passing value is 0.09.")


# ── (b) INDEPENDENT RECOMPUTE of recall at c=0.08 from scratch ───────────
# Rebuild the ground-truth `bad` mask and the standardised matrix independently,
# fit IsolationForest(contamination=0.08, random_state=0) ourselves, and recompute
# recall by hand. This never reuses the student's recalls list.
def _make_well_ref(seed=3):
    rng = np.random.default_rng(seed)
    depth = 9000 + 0.5 * np.arange(240)
    Vsh = np.clip(0.25 + 0.15 * np.sin(depth / 14) + rng.normal(0, 0.05, depth.size), 0, 1)
    phi = np.clip(0.27 * (1 - 0.8 * Vsh) + rng.normal(0, 0.02, depth.size), 0.02, 0.34)
    GR = 22 * (1 - Vsh) + 125 * Vsh + rng.normal(0, 6, depth.size)
    RHOB = (2.65 + 0.03 * Vsh) * (1 - phi) + 1.0 * phi + rng.normal(0, 0.03, depth.size)
    NPHI = phi + 0.30 * Vsh + rng.normal(0, 0.02, depth.size)
    RT = np.exp(rng.normal(0, 0.3, depth.size)) * (2 + 8 * np.clip(0.30 - phi, 0, 1)) * (1 - 0.5 * Vsh) + 0.5
    df = pd.DataFrame({"GR": GR, "RHOB": RHOB, "NPHI": NPHI, "RT": np.clip(RT, 0.3, 400)})
    bad = np.zeros(depth.size, bool)
    w = (depth >= 9030) & (depth < 9035); df.loc[w, "RHOB"] = 1.55 + rng.normal(0, 0.05, w.sum()); bad |= w
    df.loc[[60, 61, 150], "RT"] = [4500, 3800, 5200.0]; bad[[60, 61, 150]] = True
    h = (depth >= 9088) & (depth < 9092); df.loc[h, "GR"] = 330 + rng.normal(0, 10, h.sum()); bad |= h
    df.loc[[200, 201], "NPHI"] = [-0.08, 0.62]; bad[[200, 201]] = True
    return depth, df, bad

_d_ref, _well_ref, _bad_ref = _make_well_ref(3)
expect_true(int(_bad_ref.sum()) == 21,
            name="independent ground truth has 21 injected bad readings")

_Xref = _well_ref.copy()
_Xref["RT"] = np.log10(_Xref["RT"])
_Xref = StandardScaler().fit_transform(_Xref.values)
_iso_ref = IsolationForest(contamination=0.08, random_state=0).fit(_Xref)
_flag_ref = _iso_ref.predict(_Xref) == -1
_recall_ref = (_flag_ref & _bad_ref).sum() / _bad_ref.sum()
_prec_ref = (_flag_ref & _bad_ref).sum() / max(_flag_ref.sum(), 1)

# Pull the student's recall/precision at exactly c=0.08 from the standard grid.
_CONTAMS = (0.02, 0.05, 0.08, 0.11, 0.15)
_sr, _sp, _ss = qc_sensitivity(seed=3, contaminations=_CONTAMS, target_recall=0.9)
_i08 = _CONTAMS.index(0.08)
expect(_sr[_i08], float(_recall_ref), tol={"abs": 1e-6},
       name="recall at c=0.08 matches an independent from-scratch recompute",
       hint="recall = (flagged & bad).sum() / bad.sum() at contamination 0.08.")
expect(_sp[_i08], float(_prec_ref), tol={"abs": 1e-6},
       name="precision at c=0.08 matches an independent from-scratch recompute")


# ── (c) MONOTONICITY INVARIANTS -- the core teaching ────────────────────
# Looser contamination flags MORE feet, so it can only catch more (recall up)
# and can only dilute the flags (precision down). Assert on the returned lists.
expect_true(all(_sr[i] <= _sr[i + 1] + 1e-9 for i in range(len(_sr) - 1)),
            name="looser contamination never lowers recall (non-decreasing)",
            hint="Raising contamination flags a superset of feet -> recall cannot fall.")
expect_true(all(_sp[i] >= _sp[i + 1] - 1e-9 for i in range(len(_sp) - 1)),
            name="looser contamination never raises precision (non-increasing)",
            hint="Flagging more feet sweeps in good ones -> precision cannot rise.")


# ── (d) CONSISTENCY: smallest_safe is genuinely the gentlest passing setting ─
expect_true(_ss is not None,
            name="a passing contamination exists at target_recall=0.9")
_idx = _CONTAMS.index(_ss)
expect_true(_sr[_idx] >= 0.9 - 1e-9,
            name="smallest_safe's own recall clears the 0.9 target",
            hint="The chosen contamination must itself reach recall>=0.9.")
expect_true(all(r < 0.9 for r in _sr[:_idx]),
            name="every gentler setting fails the target (smallest_safe is the gentlest)",
            hint="No contamination smaller than smallest_safe may reach recall>=0.9.")

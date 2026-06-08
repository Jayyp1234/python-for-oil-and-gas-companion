import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import IsolationForest


# ── Verified log-QC well generator (do not edit) ─────────────────────────
# Copied VERBATIM from chapters/18-unsupervised-learning.qmd. A clean
# depth-ordered log run with realistic tool/sensor failures injected.
def make_well_with_bad_data(seed=3):
    """A clean depth-ordered log run (a stand-in for a real LAS) with realistic
    tool/sensor failures injected, so we know the ground truth to score against."""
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


# ── Flatline injection constants + builder (do not edit) ─────────────────
FLAT_START = 120          # index where the flatline begins
FLAT_LEN = 16             # number of constant samples
WINDOW = 5                # rolling-window length
STD_THRESH = 0.004        # a rolling std below this counts as "stuck"
ISO_CONTAM = 0.08         # IsolationForest contamination
ISO_RANDOM_STATE = 0      # IsolationForest random_state


def build_flatlined_well(seed=3):
    """Build a clean-ish well, then overwrite NPHI with its own value at
    FLAT_START across [FLAT_START : FLAT_START+FLAT_LEN]. The flatline sits at a
    perfectly NORMAL value, so it is the ONLY anomaly to score against.
    Returns (depth, df, flat_mask)."""
    depth, df, _ = make_well_with_bad_data(seed)
    df = df.copy()
    const = df["NPHI"].iloc[FLAT_START]
    df.loc[FLAT_START:FLAT_START + FLAT_LEN - 1, "NPHI"] = const
    flat_mask = np.zeros(len(df), bool)
    flat_mask[FLAT_START:FLAT_START + FLAT_LEN] = True
    return depth, df, flat_mask
# ─────────────────────────────────────────────────────────────────────────


def flatline_recall_rolling(seed=3, window=WINDOW, thresh=STD_THRESH):
    """Rolling-std contextual detector: flag depths where NPHI's trailing
    rolling standard deviation drops below thresh (the curve has stopped
    moving). Return recall against flat_mask."""
    # TODO: depth, df, flat_mask = build_flatlined_well(seed)
    # TODO: rstd = df['NPHI'].rolling(window, min_periods=window).std()
    # TODO: flagged = (rstd < thresh).fillna(False).values
    # TODO: return float((flagged & flat_mask).sum() / flat_mask.sum())
    return None


def flatline_recall_isoforest(seed=3, contamination=ISO_CONTAM):
    """Magnitude detector: standardise the well and run IsolationForest;
    return its recall on the SAME flat_mask."""
    # TODO: depth, df, flat_mask = build_flatlined_well(seed)
    # TODO: Xa = df.copy(); Xa['RT'] = np.log10(Xa['RT'])
    # TODO: Xa = StandardScaler().fit_transform(Xa.values)
    # TODO: iso = IsolationForest(contamination=contamination,
    # TODO:                       random_state=ISO_RANDOM_STATE).fit(Xa)
    # TODO: flagged = iso.predict(Xa) == -1
    # TODO: return float((flagged & flat_mask).sum() / flat_mask.sum())
    return None


# TODO: flatline_recall_rollingstd = flatline_recall_rolling(3)
# TODO: flatline_recall_iso = flatline_recall_isoforest(3)
flatline_recall_rollingstd = None
flatline_recall_iso = None

print("rolling-std detector recall:", flatline_recall_rollingstd)
print("IsolationForest recall:     ", flatline_recall_iso)

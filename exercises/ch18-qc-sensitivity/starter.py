import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import IsolationForest


# ── Verified log-QC data generator (do not edit) ─────────────────────────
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


# ── QC sweep constants (do not edit) ─────────────────────────────────────
CONTAMS = (0.02, 0.05, 0.08, 0.11, 0.15)   # contamination grid to sweep
TARGET_RECALL = 0.9                        # "catch essentially everything"


def qc_sensitivity(seed=3, contaminations=CONTAMS, target_recall=TARGET_RECALL):
    """Sweep the IsolationForest contamination over a grid on the well with
    injected faults; for each, report recall and precision against the known
    bad mask, and find the gentlest setting that still catches >=target_recall.

    Returns (recalls, precisions, smallest_safe):
      recalls       = list of floats (one per contamination, same order)
      precisions    = list of floats (one per contamination, same order)
      smallest_safe = the smallest contamination whose recall >= target_recall,
                      or None if none reach it.
    """
    # TODO: depth, well, bad = make_well_with_bad_data(seed=seed)
    # TODO: Xa = well.copy(); Xa["RT"] = np.log10(Xa["RT"])
    # TODO: Xa = StandardScaler().fit_transform(Xa.values)  # fit on THIS well
    # TODO: recalls, precisions = [], []
    # TODO: for c in contaminations:
    # TODO:     iso = IsolationForest(contamination=c, random_state=0).fit(Xa)
    # TODO:     flagged = iso.predict(Xa) == -1
    # TODO:     recalls.append(float((flagged & bad).sum() / bad.sum()))
    # TODO:     precisions.append(float((flagged & bad).sum() / max(flagged.sum(), 1)))
    # TODO: smallest_safe = next((c for c, r in zip(contaminations, recalls)
    # TODO:                       if r >= target_recall), None)
    # TODO: return recalls, precisions, smallest_safe
    return [], [], None


# TODO: recalls, precisions, smallest_safe_contamination = qc_sensitivity(3)
recalls = None
precisions = None
smallest_safe_contamination = None

print("recalls:", recalls)
print("precisions:", precisions)
print("gentlest contamination reaching recall >= 0.9:", smallest_safe_contamination)

import numpy as np


# ── Verified Chapter 19 volumetric model + input distributions (do not edit) ─
def stoiip_of(area, net, phi, sw, bo):
    """STOIIP in MMSTB. 7758 = barrels per acre-foot."""
    return 7758 * area * np.clip(net, 0, None) * np.clip(phi, 0, 1) * \
           (1 - np.clip(sw, 0, 1)) / np.clip(bo, 1.05, None) / 1e6


# Area is the dominant uncertainty (sparse well control): a wide, right-skewed
# triangular. An appraisal well HALVES that spread around the mode (1150 acres).
AREA_BASE = (700, 1150, 1900)
AREA_TIGHT = (925, 1150, 1525)
THRESHOLD = 30.0      # MMSTB -- the development decision hinges on P90 clearing this
# ── end do-not-edit ──────────────────────────────────────────────────────


def sample_stoiip(area_args, seed, K=10000):
    """Monte-Carlo STOIIP. Draw order is fixed (area, net, phi, sw, bo)."""
    rng = np.random.default_rng(seed)
    # TODO: area = rng.triangular(*area_args, K)
    # TODO: net = rng.normal(34, 3.5, K); phi = rng.normal(0.24, 0.025, K)
    # TODO: sw = rng.normal(0.30, 0.05, K); bo = rng.normal(1.25, 0.05, K)
    # TODO: return stoiip_of(area, net, phi, sw, bo)
    return np.zeros(K)


def appraisal_voi(seed=7, K=10000):
    """Tighten the area uncertainty and measure the STOIIP range shrink."""
    # TODO: base = np.percentile(sample_stoiip(AREA_BASE, seed, K), [10, 50, 90])
    # TODO: tight = np.percentile(sample_stoiip(AREA_TIGHT, seed, K), [10, 50, 90])
    # TODO: build the dict with p90/p50/p10 for base and tight, range_before,
    # TODO: range_after, and shrink_pct = (1 - range_after / range_before) * 100
    return {}


# TODO: voi = appraisal_voi()
voi = {}

print("VOI summary:", voi)

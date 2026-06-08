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
    """Monte-Carlo STOIIP. Draw order is fixed (area, net, phi, sw, bo) so that
    changing ONLY the area distribution is a controlled experiment -- every other
    input draws the same values for a given seed."""
    rng = np.random.default_rng(seed)
    area = rng.triangular(*area_args, K)
    net = rng.normal(34, 3.5, K)               # ft, field-wide net pay
    phi = rng.normal(0.24, 0.025, K)
    sw = rng.normal(0.30, 0.05, K)
    bo = rng.normal(1.25, 0.05, K)
    return stoiip_of(area, net, phi, sw, bo)


def appraisal_voi(seed=7, K=10000):
    """Quantify what tightening the area uncertainty (a successful appraisal well)
    does to the STOIIP P10-P90 range. Returns a dict of percentiles and the shrink."""
    base = np.percentile(sample_stoiip(AREA_BASE, seed, K), [10, 50, 90])    # P90, P50, P10
    tight = np.percentile(sample_stoiip(AREA_TIGHT, seed, K), [10, 50, 90])
    range_before = float(base[2] - base[0])
    range_after = float(tight[2] - tight[0])
    return dict(
        p90_base=float(base[0]), p50_base=float(base[1]), p10_base=float(base[2]),
        p90_tight=float(tight[0]), p50_tight=float(tight[1]), p10_tight=float(tight[2]),
        range_before=range_before, range_after=range_after,
        shrink_pct=(1 - range_after / range_before) * 100,
    )


voi = appraisal_voi()

print(f"base  STOIIP  P90 {voi['p90_base']:.1f}  P50 {voi['p50_base']:.1f}  P10 {voi['p10_base']:.1f}  (range {voi['range_before']:.1f})")
print(f"after appraisal P90 {voi['p90_tight']:.1f}  P50 {voi['p50_tight']:.1f}  P10 {voi['p10_tight']:.1f}  (range {voi['range_after']:.1f})")
print(f"the appraisal shrinks the P10-P90 range by {voi['shrink_pct']:.0f}% and lifts P90 from "
      f"{voi['p90_base']:.1f} to {voi['p90_tight']:.1f} MMSTB (threshold {THRESHOLD:.0f})")

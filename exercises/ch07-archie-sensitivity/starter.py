import numpy as np
import pandas as pd

np.random.seed(7)
depth = np.arange(7000.0, 7850.0, 0.5)
_cond = [depth < 7200, depth < 7400, depth < 7600, depth < 7700, depth >= 7700]
_gr   = np.select(_cond, [105.0, 40.0, 32.0, 110.0, 45.0])
_rt   = np.select(_cond, [4.0,   2.2,  35.0, 4.0,   2.5])
_rhob = np.select(_cond, [2.54,  2.31, 2.26, 2.55,  2.33])
_nphi = np.select(_cond, [0.33,  0.21, 0.17, 0.34,  0.22])
logs = pd.DataFrame({
    "DEPTH": depth,
    "GR":   _gr   + np.random.normal(0, 4.0,  len(depth)),
    "RT":   _rt   * np.exp(np.random.normal(0, 0.10, len(depth))),
    "RHOB": _rhob + np.random.normal(0, 0.02, len(depth)),
    "NPHI": np.clip(_nphi + np.random.normal(0, 0.015, len(depth)), 0.0, 1.0),
})
STEP_FT = 0.5

PAY_TOP_FT = 7400.0
PAY_BASE_FT = 7600.0


def build_phie(logs):
    """Effective porosity over the whole log (linear Vsh -> PHID -> PHIE)."""
    # TODO: gr_clean / gr_shale from the 5th / 95th GR percentiles
    # TODO: IGR -> Vsh (clip 0..1)
    # TODO: PHID = (2.65 - RHOB)/(2.65 - 1.0), clip 0..0.45
    # TODO: PHIA = (PHID + NPHI)/2 ; PHIE = PHIA*(1 - Vsh), clip 0..0.40
    pass


def archie_sw(phie, rt, a, m, n, Rw):
    """Vectorized Archie Sw, clipped 0..1; Sw = 1.0 where PHIE <= 0.01."""
    # TODO: Sw = ((a*Rw)/(phie**m * rt))**(1/n), guard PHIE <= 0.01 -> 1.0
    pass


def pay_zone_mean_sw(logs, a, m, n, Rw):
    """Mean Archie Sw over the 7400-7600 ft pay zone."""
    # TODO: build PHIE, mask 7400 <= DEPTH < 7600, return mean Sw
    pass


sens = {
    "base":    None,  # TODO a=.81, m=2.0, n=2.0, Rw=.04
    "high_m":  None,  # TODO m=2.3
    "high_rw": None,  # TODO Rw=.08
}
moves_sw_most = None  # TODO "high_m" or "high_rw"

print("pay-zone mean Sw:", sens)
print("parameter that moves Sw most:", moves_sw_most)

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
    gr_clean = logs["GR"].quantile(0.05)
    gr_shale = logs["GR"].quantile(0.95)
    igr = (logs["GR"] - gr_clean) / (gr_shale - gr_clean)
    vsh = igr.clip(0.0, 1.0)

    phid = ((2.65 - logs["RHOB"]) / (2.65 - 1.0)).clip(0.0, 0.45)
    phia = (phid + logs["NPHI"]) / 2.0
    phie = (phia * (1.0 - vsh)).clip(0.0, 0.40)
    return phie


def archie_sw(phie, rt, a, m, n, Rw):
    """Vectorized Archie Sw, clipped 0..1; Sw = 1.0 where PHIE <= 0.01."""
    phie = np.asarray(phie, dtype=float)
    rt = np.asarray(rt, dtype=float)
    with np.errstate(divide="ignore", invalid="ignore"):
        sw = ((a * Rw) / (phie ** m * rt)) ** (1.0 / n)
    sw = np.where(phie > 0.01, sw, 1.0)
    return np.clip(sw, 0.0, 1.0)


def pay_zone_mean_sw(logs, a, m, n, Rw):
    """Mean Archie Sw over the 7400-7600 ft pay zone."""
    phie = build_phie(logs)
    mask = (logs["DEPTH"] >= PAY_TOP_FT) & (logs["DEPTH"] < PAY_BASE_FT)
    sw = archie_sw(phie[mask].to_numpy(), logs["RT"][mask].to_numpy(),
                   a, m, n, Rw)
    return float(np.mean(sw))


sens = {
    "base":    pay_zone_mean_sw(logs, a=0.81, m=2.0, n=2.0, Rw=0.04),
    "high_m":  pay_zone_mean_sw(logs, a=0.81, m=2.3, n=2.0, Rw=0.04),
    "high_rw": pay_zone_mean_sw(logs, a=0.81, m=2.0, n=2.0, Rw=0.08),
}

_d_m = abs(sens["high_m"] - sens["base"])
_d_rw = abs(sens["high_rw"] - sens["base"])
moves_sw_most = "high_rw" if _d_rw > _d_m else "high_m"

print("pay-zone mean Sw:", sens)
print("parameter that moves Sw most:", moves_sw_most)

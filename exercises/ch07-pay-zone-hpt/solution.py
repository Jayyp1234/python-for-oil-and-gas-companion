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

# Petrophysical constants (chapter base case).
RHO_MATRIX, RHO_FLUID = 2.65, 1.0
A, M, N, RW = 0.81, 2.0, 2.0, 0.04
VSH_CUT, PHIE_CUT, SW_CUT = 0.40, 0.08, 0.60


def add_pipeline_columns(logs):
    """Return a copy of logs with VSHALE, PHIE, SW, and NET_PAY columns."""
    out = logs.copy()

    gr_clean = out["GR"].quantile(0.05)
    gr_shale = out["GR"].quantile(0.95)
    igr = (out["GR"] - gr_clean) / (gr_shale - gr_clean)
    out["VSHALE"] = igr.clip(0.0, 1.0)

    phid = ((RHO_MATRIX - out["RHOB"]) / (RHO_MATRIX - RHO_FLUID)).clip(0.0, 0.45)
    phia = (phid + out["NPHI"]) / 2.0
    out["PHIE"] = (phia * (1.0 - out["VSHALE"])).clip(0.0, 0.40)

    sw = np.where(
        out["PHIE"] > 0.01,
        ((A * RW) / (out["PHIE"] ** M * out["RT"])) ** (1.0 / N),
        1.0,
    )
    out["SW"] = pd.Series(sw, index=out.index).clip(0.0, 1.0)

    out["NET_PAY"] = (
        (out["VSHALE"] < VSH_CUT) & (out["PHIE"] > PHIE_CUT) & (out["SW"] < SW_CUT)
    )
    return out


def pay_zones(logs, step_ft, min_thickness_ft=2.0):
    """List of (top_ft, base_ft, thickness_ft) continuous net-pay intervals."""
    df = add_pipeline_columns(logs)
    mask = df["NET_PAY"].to_numpy()
    d = df["DEPTH"].to_numpy()

    zones = []
    i, n = 0, len(mask)
    while i < n:
        if mask[i]:
            j = i
            while j + 1 < n and mask[j + 1]:
                j += 1
            top = float(d[i])
            base = float(d[j]) + step_ft
            thickness = base - top
            if thickness >= min_thickness_ft:
                zones.append((top, base, thickness))
            i = j + 1
        else:
            i += 1
    return zones


def zone_stats(logs, top_ft, base_ft):
    """Return {thickness_ft, phie, sw, hpt} for top_ft <= DEPTH < base_ft."""
    df = add_pipeline_columns(logs)
    sel = df[(df["DEPTH"] >= top_ft) & (df["DEPTH"] < base_ft)]
    thickness_ft = float(base_ft - top_ft)
    phie = float(sel["PHIE"].mean())
    sw = float(sel["SW"].mean())
    hpt = thickness_ft * phie * (1.0 - sw)
    return {"thickness_ft": thickness_ft, "phie": phie, "sw": sw, "hpt": hpt}


def rank_zones(logs):
    """pay_zones enriched with stats, sorted by hpt descending."""
    enriched = []
    for top, base, _thick in pay_zones(logs, STEP_FT):
        stats = zone_stats(logs, top, base)
        enriched.append({"top_ft": top, "base_ft": base, **stats})
    enriched.sort(key=lambda z: z["hpt"], reverse=True)
    return enriched


zones = pay_zones(logs, STEP_FT)
print(f"pay zones ({len(zones)}):", zones)
ranked = rank_zones(logs)
best = ranked[0]
print(f"best zone {best['top_ft']:.0f}-{best['base_ft']:.0f} ft  "
      f"thickness={best['thickness_ft']:.1f} ft  "
      f"phie={best['phie']:.3f}  sw={best['sw']:.3f}  hpt={best['hpt']:.2f}")

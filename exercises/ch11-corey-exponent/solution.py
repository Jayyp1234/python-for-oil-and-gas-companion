import numpy as np
import matplotlib.pyplot as plt


# ── Embedded Corey relative-permeability helper (do not edit) ────────────
def corey_relperm(Sw, Swi, Sor, kro_max=0.8, krw_max=0.3, no=2.0, nw=3.0):
    Sn = np.clip((Sw - Swi) / (1 - Swi - Sor), 0, 1)
    return kro_max * (1 - Sn) ** no, krw_max * Sn ** nw


# ── OML 58 SCAL endpoints + shared saturation grid ──────────────────────
SWI = 0.2          # connate water saturation (sw, v/v)
SOR = 0.2          # residual oil saturation (sw, v/v)
KRO_MAX = 0.8      # oil endpoint relative permeability
KRW_MAX = 0.3      # water endpoint relative permeability
NO = 2.0           # oil Corey exponent (held fixed)
NPTS = 401
SW = np.linspace(SWI, 1 - SOR, NPTS)   # shared Sw grid (sw, v/v)
NW_LIST = [2, 3, 4]                    # water Corey exponents to compare


def kr_curves(nw_list):
    """Dict mapping each nw -> (kro, krw) arrays on the shared SW grid.

    Oil exponent is fixed at no=NO; only the water exponent nw varies.
    """
    return {
        nw: corey_relperm(SW, SWI, SOR, kro_max=KRO_MAX, krw_max=KRW_MAX,
                          no=NO, nw=nw)
        for nw in nw_list
    }


curves_by_nw = kr_curves(NW_LIST)


def plot_kr_families(nw_list):
    """Plot kro(Sw) and krw(Sw) for every nw on one axes; return the Figure."""
    fig, ax = plt.subplots(figsize=(7, 5))
    curves = kr_curves(nw_list)
    for nw in nw_list:
        kro, krw = curves[nw]
        ax.plot(SW, kro, lw=1.6, ls="--", label=f"kro (no={NO:g})" if nw == nw_list[0] else None)
        ax.plot(SW, krw, lw=1.8, label=f"krw (nw={nw})")
    ax.set_xlabel("Water saturation Sw (v/v)")
    ax.set_ylabel("Relative permeability kr")
    ax.set_title("OML 58 Corey curves: water-exponent sensitivity")
    ax.legend(loc="upper center")
    ax.grid(True, alpha=0.25)
    return fig


fig = plot_kr_families(NW_LIST)
print("krw at Sw=1-Sor by nw:",
      {nw: round(float(curves_by_nw[nw][1][-1]), 4) for nw in NW_LIST})
plt.show()

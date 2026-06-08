import numpy as np
import matplotlib.pyplot as plt


# ── Embedded relperm + fractional-flow helpers (do not edit) ─────────────
def corey_relperm(Sw, Swi, Sor, kro_max=0.8, krw_max=0.3, no=2.0, nw=3.0):
    Sn = np.clip((Sw - Swi) / (1 - Swi - Sor), 0, 1)
    return kro_max * (1 - Sn) ** no, krw_max * Sn ** nw


def fractional_flow(Sw, Swi, Sor, mu_o, mu_w, **kw):
    kro, krw = corey_relperm(Sw, Swi, Sor, **kw)
    return (krw / mu_w) / (krw / mu_w + kro / mu_o + 1e-30)


# ── OML 58 waterflood: fixed saturation grid + viscosity sweep ───────────
SWI = 0.2                 # connate water saturation (v/v)
SOR = 0.2                 # residual oil saturation (v/v)
NPTS = 501
SW = np.linspace(SWI, 1 - SOR, NPTS)   # shared Sw grid (sw, v/v)
MU_W_CP = 0.5             # water viscosity held fixed (cp)
M_LIST = [2, 10, 50]      # oil/water viscosity ratios M = mu_o / mu_w


def fw_curves(M_list):
    """Dict mapping each M -> fractional_flow on the shared SW grid.

    For each M the oil viscosity is mu_o_cp = M * MU_W_CP; water stays MU_W_CP.
    """
    return {M: fractional_flow(SW, SWI, SOR, M * MU_W_CP, MU_W_CP) for M in M_list}


def welge_front(Sw, fw, Swi):
    """Welge front saturation: the Sw that maximises fw / (Sw - Swi).

    The first grid point has Sw == Swi (zero denominator) -- guard it and
    ignore that point. Return the Sw value at the arg-max as a float.
    """
    Sw = np.asarray(Sw, dtype=float)
    fw = np.asarray(fw, dtype=float)
    slope = fw / (Sw - Swi + 1e-12)
    valid = Sw > Swi + 1e-9                     # drop the connate-water point
    idx = int(np.argmax(np.where(valid, slope, -np.inf)))
    return float(Sw[idx])


front_by_M = {M: welge_front(SW, fw_curves([M])[M], SWI) for M in M_LIST}


def plot_fw_curves(M_list):
    """One f_w(Sw) line per M, with labels, a title, and a legend; return fig."""
    fig, ax = plt.subplots(figsize=(7, 5))
    curves = fw_curves(M_list)
    for M in M_list:
        ax.plot(SW, curves[M], lw=1.8, label=f"M = {M}")
    ax.set_xlabel("Water saturation Sw (v/v)")
    ax.set_ylabel("Fractional flow of water fw")
    ax.set_title("OML 58 fractional flow vs mobility ratio M")
    ax.legend(loc="upper left")
    ax.grid(True, alpha=0.25)
    return fig


fig = plot_fw_curves(M_LIST)
print("front saturations Sw_f by M:", front_by_M)
plt.show()

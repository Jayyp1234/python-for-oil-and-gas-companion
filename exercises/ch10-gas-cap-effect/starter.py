import numpy as np
import pandas as pd


# ── MBE machinery (provided - do NOT change) ─────────────────────────────
def calculate_mbe_terms(P, Np, Gp, Wp, Bo, Bg, Rs, Bw, Boi, Bgi, Rsi, Swi, cw, cf, Pi):
    P = np.asarray(P, float); Np = np.asarray(Np, float); Gp = np.asarray(Gp, float)
    Wp = np.asarray(Wp, float); Bo = np.asarray(Bo, float); Bg = np.asarray(Bg, float); Rs = np.asarray(Rs, float)
    dP = Pi - P
    Rp = np.where(Np > 0, Gp / Np, 0.0)
    F   = Np * (Bo + (Rp - Rs) * Bg) + Wp * Bw           # underground withdrawal (RB)
    Eo  = (Bo - Boi) + (Rsi - Rs) * Bg                   # oil + dissolved-gas expansion
    Efw = Boi * (cw * Swi + cf) * dP / (1.0 - Swi)       # rock + connate-water expansion
    Eg  = Boi / Bgi * (Bg - Bgi)                          # gas-cap expansion (per unit m)
    return F, Eo, Eg, Efw, Rp, dP


def ooip_through_origin(x, F):
    x = np.asarray(x, float); F = np.asarray(F, float)
    N = np.sum(x * F) / np.sum(x * x)                     # least-squares slope through origin
    ss_res = np.sum((F - N * x) ** 2)
    ss_tot = np.sum((F - np.mean(F)) ** 2)
    r2 = 1.0 - ss_res / ss_tot
    return N, r2


# ── Egret-D block (OML 58) - gas-cap reservoir, Bg RISES as P drops ──────
P_psi  = np.array([4000.0, 3800.0, 3600.0, 3400.0, 3200.0, 3000.0])
Np_stb = np.array([0.0, 192666.0, 384411.0, 575243.0, 765167.0, 954191.0])
Bo     = np.array([1.31000, 1.31314, 1.31629, 1.31943, 1.32258, 1.32572])  # rises as P drops
Rs     = np.full(6, 600.0)            # constant above the bubble point
Bg     = np.array([0.00087, 0.00092, 0.00097, 0.00103, 0.00109, 0.00116])  # gas cap swells
Bw     = 1.02
Wp_stb = np.zeros(6)
Gp_scf = Np_stb * 600.0               # Gp = Np * Rsi above Pb
Boi, Bgi, Rsi, Swi, cw, cf, Pi = 1.31000, 0.00087, 600.0, 0.22, 3.2e-6, 5.0e-6, 4000.0
M_GASCAP = 0.4                        # known gas-cap size for Egret-D


def mbe_terms():
    """Return {'F','Eo','Eg','Efw'} as length-6 arrays from the canonical data."""
    # TODO: F, Eo, Eg, Efw, Rp, dP = calculate_mbe_terms(
    #           P_psi, Np_stb, Gp_scf, Wp_stb, Bo, Bg, Rs, Bw,
    #           Boi, Bgi, Rsi, Swi, cw, cf, Pi)
    # TODO: return {"F": F, "Eo": Eo, "Eg": Eg, "Efw": Efw}
    pass


def ooip_with_gascap(F, Eo, Efw, Eg, m):
    """OOIP (STB): fit F vs x = Eo + Efw + m*Eg through the origin (skip t=0)."""
    # TODO: x = Eo + Efw + m * Eg
    # TODO: N, r2 = ooip_through_origin(x[1:], F[1:])   # skip the t=0 point
    # TODO: return float(N)
    pass


def compare_gascap():
    """Compare OOIP with the gas cap (m=0.4) vs ignoring it (m=0)."""
    # TODO: t = mbe_terms()
    # TODO: n_with_cap = ooip_with_gascap(t["F"], t["Eo"], t["Efw"], t["Eg"], M_GASCAP)
    # TODO: n_no_cap   = ooip_with_gascap(t["F"], t["Eo"], t["Efw"], t["Eg"], 0.0)
    # TODO: return {"n_with_cap": n_with_cap, "n_no_cap": n_no_cap,
    #               "overestimate": n_no_cap - n_with_cap}
    pass


result = None  # TODO: compare_gascap()

if result is None:
    print("result: None")
else:
    print(f"N (with gas cap, m=0.4) = {result['n_with_cap']:,.0f} STB")
    print(f"N (ignoring gas cap)    = {result['n_no_cap']:,.0f} STB")
    print(f"over-estimate           = {result['overestimate']:,.0f} STB")

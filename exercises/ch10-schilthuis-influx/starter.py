import numpy as np
import pandas as pd


# ── MBE machinery (given - do not edit) ──────────────────────────────────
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


# ── OML 58 undersaturated reservoir - annual pressure history ────────────
P_psi  = np.array([4000.0, 3800.0, 3600.0, 3400.0, 3200.0, 3000.0])
Np_stb = np.array([0.0, 192666.0, 384411.0, 575243.0, 765167.0, 954191.0])
Bo     = np.array([1.31000, 1.31314, 1.31629, 1.31943, 1.32258, 1.32572])  # RISES as P drops
Rs     = np.full(6, 600.0)            # constant above the bubble point
Bg     = np.full(6, 0.00090)          # cancels above Pb (Rp - Rs = 0); present for the signature
Bw     = 1.02
Wp_stb = np.zeros(6)
Gp_scf = Np_stb * 600.0               # Gp = Np * Rsi above Pb
Boi, Bgi, Rsi, Swi, cw, cf, Pi = 1.31000, 0.00087, 600.0, 0.22, 3.2e-6, 5.0e-6, 4000.0

# Schilthuis steady-state aquifer: influx constant and annual time step.
K_RB_PSI_YR = 150.0
DT_YR = 1.0

# MBE terms, already computed for you.
F, Eo, Eg, Efw, Rp, dP = calculate_mbe_terms(
    P_psi, Np_stb, Gp_scf, Wp_stb, Bo, Bg, Rs, Bw,
    Boi, Bgi, Rsi, Swi, cw, cf, Pi,
)


def cumulative_we(P_psi, Pi, k, dt=1.0):
    """Schilthuis cumulative water influx We (RB) at each pressure step.

    We(t) = k * running cumulative sum of (Pi - P) * dt.
    We[0] = 0 (zero drawdown at Pi); strictly increasing thereafter.
    """
    # TODO: drawdown = Pi - np.asarray(P_psi, float)
    # TODO: return k * np.cumsum(drawdown * dt)
    pass


def ooip_with_influx(F, Eo, Efw, We):
    """OOIP (STB) with aquifer support removed from the withdrawal.

    Regress the influx-corrected withdrawal (F - We) against (Eo + Efw)
    through the origin (skipping the t=0 row) and return the slope N.
    """
    # TODO: x = (np.asarray(Eo, float) + np.asarray(Efw, float))[1:]
    # TODO: f_corr = (np.asarray(F, float) - np.asarray(We, float))[1:]
    # TODO: N, _ = ooip_through_origin(x, f_corr)
    # TODO: return N
    pass


we_rb = None                  # TODO: cumulative_we(P_psi, Pi, K_RB_PSI_YR)
ooip_no_influx_stb = None     # TODO: ooip_through_origin((Eo + Efw)[1:], F[1:])[0]
ooip_with_influx_stb = None   # TODO: ooip_with_influx(F, Eo, Efw, we_rb)


if we_rb is None or ooip_no_influx_stb is None or ooip_with_influx_stb is None:
    print("we_rb / OOIP: None - fill in the TODOs")
else:
    print("We (RB) by year:", np.round(we_rb, 0))
    print(f"OOIP, no influx   = {ooip_no_influx_stb:,.0f} STB")
    print(f"OOIP, with influx = {ooip_with_influx_stb:,.0f} STB")
    drop = 100.0 * (1.0 - ooip_with_influx_stb / ooip_no_influx_stb)
    print(f"ignoring We overstates OOIP by {drop:,.1f}%")

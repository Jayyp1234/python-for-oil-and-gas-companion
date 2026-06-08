import numpy as np
import pandas as pd


# ── MBE engine (provided - do NOT modify) ────────────────────────────────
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


# ── NEMBE-12 below-bubble-point history (OML 58), Pb = 2800 psi ───────────
P_psi  = np.array([2800.0, 2600.0, 2400.0])
Np_stb = np.array([1_100_000.0, 1_300_000.0, 1_500_000.0])
Bo     = np.array([1.330, 1.310, 1.290])      # SHRINKS as gas leaves the oil
Rs     = np.array([600.0, 540.0, 480.0])      # solution GOR drops below Pb
Bg     = np.array([0.00100, 0.00120, 0.00150])  # free-gas FVF grows
Rp_gor = np.array([600.0, 650.0, 720.0])      # produced GOR climbs above Rs
Gp_scf = Rp_gor * Np_stb                       # Gp = Rp * Np
Bw     = 1.02
Wp_stb = np.zeros(3)

# Initial properties - same as the canonical undersaturated study.
Boi, Bgi, Rsi, Swi, cw, cf, Pi = 1.31000, 0.00087, 600.0, 0.22, 3.2e-6, 5.0e-6, 4000.0


def below_pb_terms(P, Np, Gp, Wp, Bo, Bg, Rs, Bw):
    """Return (F, Eo) from calculate_mbe_terms using the module initial props."""
    # TODO: F, Eo, Eg, Efw, Rp, dP = calculate_mbe_terms(
    #           P, Np, Gp, Wp, Bo, Bg, Rs, Bw, Boi, Bgi, Rsi, Swi, cw, cf, Pi)
    # TODO: return F, Eo
    pass


def naive_F(Np, Bo):
    """The WRONG shortcut: drop the gas term and use F = Np * Bo."""
    # TODO: return np.asarray(Np, float) * np.asarray(Bo, float)
    pass


# TODO: F_full, Eo = below_pb_terms(P_psi, Np_stb, Gp_scf, Wp_stb, Bo, Bg, Rs, Bw)
F_full = None
Eo = None
# TODO: F_naive = naive_F(Np_stb, Bo)
F_naive = None
# TODO: F_gap = F_full - F_naive
F_gap = None


if F_full is None or F_naive is None or F_gap is None:
    print("F_full / F_naive / F_gap: None")
else:
    for i, p in enumerate(P_psi):
        print(f"P={p:.0f}  F_full={F_full[i]:,.0f}  F_naive={F_naive[i]:,.0f}  "
              f"gap={F_gap[i]:,.0f}  Eo={Eo[i]:.4f}")

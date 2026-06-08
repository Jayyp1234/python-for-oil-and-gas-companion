import numpy as np
import pandas as pd


# ── MBE helpers (provided - do not change) ───────────────────────────────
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


# ── OD-014 production + PVT history (OML 58, undersaturated block) ────────
# Pressure stays ABOVE the bubble point: Bo RISES as P drops (oil swells),
# Rs is constant, and the free-gas term cancels (Rp - Rs = 0) so F = Np * Bo.
P_psi  = np.array([4000.0, 3800.0, 3600.0, 3400.0, 3200.0, 3000.0])
Np_stb = np.array([0.0, 192666.0, 384411.0, 575243.0, 765167.0, 954191.0])
Bo     = np.array([1.31000, 1.31314, 1.31629, 1.31943, 1.32258, 1.32572])  # RISES as P drops
Rs     = np.full(6, 600.0)            # constant above the bubble point
Bg     = np.full(6, 0.00090)          # cancels above Pb (Rp - Rs = 0); present for the signature
Bw     = 1.02
Wp_stb = np.zeros(6)
Gp_scf = Np_stb * 600.0               # Gp = Np * Rsi above Pb
Boi, Bgi, Rsi, Swi, cw, cf, Pi = 1.31000, 0.00087, 600.0, 0.22, 3.2e-6, 5.0e-6, 4000.0


def diagnose(P, Np, Gp, Wp, Bo, Bg, Rs, Bw, Boi, Bgi, Rsi, Swi, cw, cf, Pi):
    """Compute F/Et after t=0 and name the drive mechanism.

    Returns (ratios, label) where:
      ratios -> np.array of F / Et for every step after the first row,
      label  -> "depletion" if std/mean < 0.02 (flat), else "water drive"
                if rising, else "gas cap" if falling.
    """
    # TODO: F, Eo, _, Efw, _, _ = calculate_mbe_terms(...)
    # TODO: Et = Eo + Efw
    # TODO: ratios = (F / Et)[1:]            # skip t=0 where Et == 0
    # TODO: cov = ratios.std() / ratios.mean()
    # TODO: if cov < 0.02: label = "depletion"
    # TODO: elif ratios[-1] > ratios[0]: label = "water drive"
    # TODO: else: label = "gas cap"
    # TODO: return ratios, label
    pass


ratios = None  # TODO: ratios, label = diagnose(P_psi, Np_stb, Gp_scf, Wp_stb, Bo, Bg, Rs, Bw, Boi, Bgi, Rsi, Swi, cw, cf, Pi)
label = None

if ratios is None:
    print("ratios: None  label: None")
else:
    print(f"F/Et per step (STB): {np.array2string(ratios, precision=0)}")
    print(f"mean F/Et = {ratios.mean():,.0f} STB   "
          f"CoV = {ratios.std() / ratios.mean():.5f}")
    print(f"drive diagnosis -> {label.upper()}")

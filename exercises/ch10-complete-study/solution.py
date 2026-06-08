import numpy as np
import pandas as pd


# ── D-Block pressure-production history (OML 58), all above the bubble point ──
P_psi  = np.array([4000.0, 3800.0, 3600.0, 3400.0, 3200.0, 3000.0])
Np_stb = np.array([0.0, 192666.0, 384411.0, 575243.0, 765167.0, 954191.0])
Bo     = np.array([1.31000, 1.31314, 1.31629, 1.31943, 1.32258, 1.32572])  # RISES as P drops
Rs     = np.full(6, 600.0)            # constant above the bubble point
Bg     = np.full(6, 0.00090)          # cancels above Pb (Rp - Rs = 0); present for the signature
Bw     = 1.02
Wp_stb = np.zeros(6)
Gp_scf = Np_stb * 600.0               # Gp = Np * Rsi above Pb

# Initial conditions.
Boi, Bgi, Rsi, Swi, cw, cf, Pi = 1.31000, 0.00087, 600.0, 0.22, 3.2e-6, 5.0e-6, 4000.0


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


def material_balance_study(P_psi, Np_stb, Bo, Rs, Bg, Bw, Wp_stb, Gp_scf,
                           Boi, Bgi, Rsi, Swi, cw, cf, Pi):
    """One-call reservoir study on fresh pressure-production data.

    Returns a dict with ooip_stb, r2, drive, rf, withdrawal_rb.
    """
    F, Eo, Eg, Efw, Rp, dP = calculate_mbe_terms(
        P_psi, Np_stb, Gp_scf, Wp_stb, Bo, Bg, Rs, Bw,
        Boi, Bgi, Rsi, Swi, cw, cf, Pi
    )
    x = Eo + Efw

    # Havlena-Odeh straight line through the origin, dropping the t = 0 row.
    ooip_stb, r2 = ooip_through_origin(x[1:], F[1:])

    # Drive plot F/(Eo+Efw): flat -> depletion; rising -> external drive.
    y = F[1:] / x[1:]
    rise = y[-1] / y[0]
    if rise <= 1.03:
        drive = "depletion"
    elif rise > 1.15:
        drive = "water drive"
    else:
        drive = "gas cap"

    Np_last = np.asarray(Np_stb, float)[-1]
    rf = Np_last / ooip_stb
    withdrawal_rb = float(F[-1])

    return {
        "ooip_stb": float(ooip_stb),
        "r2": float(r2),
        "drive": drive,
        "rf": float(rf),
        "withdrawal_rb": float(withdrawal_rb),
    }


study = material_balance_study(
    P_psi, Np_stb, Bo, Rs, Bg, Bw, Wp_stb, Gp_scf,
    Boi, Bgi, Rsi, Swi, cw, cf, Pi
)

print(f"OOIP        = {study['ooip_stb']:,.0f} STB")
print(f"R^2         = {study['r2']:.6f}")
print(f"drive       = {study['drive']}")
print(f"RF          = {study['rf'] * 100:.2f} %")
print(f"withdrawal  = {study['withdrawal_rb']:,.0f} RB")

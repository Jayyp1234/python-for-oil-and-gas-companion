import numpy as np
import pandas as pd


# ── MBE helpers (use verbatim - do not change) ───────────────────────────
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


# ── OD-014 undersaturated reservoir (OML 58) - all pressures above Pb ─────
P_psi  = np.array([4000.0, 3800.0, 3600.0, 3400.0, 3200.0, 3000.0])
Np_stb = np.array([0.0, 192666.0, 384411.0, 575243.0, 765167.0, 954191.0])
Bo     = np.array([1.31000, 1.31314, 1.31629, 1.31943, 1.32258, 1.32572])  # RISES as P drops
Rs     = np.full(6, 600.0)            # constant above the bubble point
Bg     = np.full(6, 0.00090)          # cancels above Pb (Rp - Rs = 0); present for the signature
Bw     = 1.02
Wp_stb = np.zeros(6)
Gp_scf = Np_stb * 600.0               # Gp = Np * Rsi above Pb
Boi, Bgi, Rsi, Swi, cw, cf, Pi = 1.31000, 0.00087, 600.0, 0.22, 3.2e-6, 5.0e-6, 4000.0


def mbe_terms():
    """Return {"F", "Eo", "Eg", "Efw"} arrays for OD-014 (one value per step)."""
    # TODO: call calculate_mbe_terms with the OD-014 inputs above. Its order is
    #   calculate_mbe_terms(P, Np, Gp, Wp, Bo, Bg, Rs, Bw, Boi, Bgi, Rsi, Swi, cw, cf, Pi)
    # It returns F, Eo, Eg, Efw, Rp, dP - keep the first four.
    # TODO: return {"F": F, "Eo": Eo, "Eg": Eg, "Efw": Efw}
    pass


def dominant_drive_term(Eo, Efw):
    """At the LAST step, "Eo" if oil expansion is larger, else "Efw"."""
    # TODO: compare Eo[-1] vs Efw[-1]; return "Eo" if Eo[-1] >= Efw[-1] else "Efw"
    pass


terms = None  # TODO: mbe_terms()
drive = None  # TODO: dominant_drive_term(terms["Eo"], terms["Efw"])

if terms is None:
    print("terms: None")
else:
    df = pd.DataFrame({
        "P_psi": P_psi,
        "F_rb": terms["F"],
        "Eo": terms["Eo"],
        "Efw": terms["Efw"],
        "Eg": terms["Eg"],
    })
    print(df.to_string(index=False))
    print(f"\ndominant drive term at last step: {drive}")

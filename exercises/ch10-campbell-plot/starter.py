import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# ── Otumara-4 (OML 58) - undersaturated, six pressure surveys ────────────
# Pressure stays ABOVE the bubble point, so the oil keeps expanding as P
# drops: Bo RISES toward Pb, and the dissolved gas stays in solution
# (Rs constant). The gas term in F cancels because Rp - Rs = 0 here.
P_psi  = np.array([4000.0, 3800.0, 3600.0, 3400.0, 3200.0, 3000.0])
Np_stb = np.array([0.0, 192666.0, 384411.0, 575243.0, 765167.0, 954191.0])
Bo     = np.array([1.31000, 1.31314, 1.31629, 1.31943, 1.32258, 1.32572])  # RISES as P drops
Rs     = np.full(6, 600.0)            # constant above the bubble point
Bg     = np.full(6, 0.00090)          # cancels above Pb (Rp - Rs = 0); present for the signature
Bw     = 1.02
Wp_stb = np.zeros(6)
Gp_scf = Np_stb * 600.0               # Gp = Np * Rsi above Pb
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


def campbell(P, Np, Gp, Wp, Bo, Bg, Rs, Bw, Boi, Bgi, Rsi, Swi, cw, cf, Pi):
    """Campbell diagnostic: return (np_array, f_over_et) skipping t=0.

    F / Et should be ~flat (≈ OOIP) for a pure-depletion reservoir.
    """
    # TODO: F, Eo, Eg, Efw, Rp, dP = calculate_mbe_terms(P, Np, Gp, Wp, Bo, Bg,
    #                                                     Rs, Bw, Boi, Bgi, Rsi,
    #                                                     Swi, cw, cf, Pi)
    # TODO: Et = Eo + Efw
    # TODO: drop the first survey (t = 0, where F = Et = 0)
    #       np_prod  = np.asarray(Np, float)[1:]
    #       f_over_et = (F / Et)[1:]
    # TODO: return np_prod, f_over_et
    pass


np_array = None       # TODO: campbell(...)[0]
f_over_et = None      # TODO: campbell(...)[1]

# TODO: build a figure - scatter/line of f_over_et vs np_array, plus a
#       horizontal reference at the mean via ax.axhline(...).
# fig, ax = plt.subplots(figsize=(9, 5))
# ax.plot(np_array, f_over_et, "o-", label="F / Et")
# ax.axhline(np.mean(f_over_et), color="firebrick", linestyle="--", label="mean (≈ OOIP)")
# ax.set_xlabel("Cumulative oil produced  Np (STB)")
# ax.set_ylabel("F / Et  (STB)")
# ax.set_title("Otumara-4 Campbell plot - flat = depletion drive")
# ax.legend(); ax.grid(True, alpha=0.3)
# plt.show()

if np_array is None or f_over_et is None:
    print("campbell() not implemented yet")
else:
    print("Np (STB)        F/Et (STB)")
    for n, r in zip(np.asarray(np_array), np.asarray(f_over_et)):
        print(f"{n:>12,.0f}  {r:>14,.0f}")
    mean_ooip = float(np.mean(f_over_et))
    spread = float(np.max(f_over_et) - np.min(f_over_et))
    print(f"\nmean F/Et   = {mean_ooip:,.0f} STB  (≈ OOIP)")
    print(f"spread      = {spread:,.0f} STB  ({100 * spread / mean_ooip:.3f}% of mean)")

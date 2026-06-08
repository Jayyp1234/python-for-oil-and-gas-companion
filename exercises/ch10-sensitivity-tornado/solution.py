import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# ── Material-balance helpers (DO NOT EDIT - copy verbatim) ───────────────
def calculate_mbe_terms(P, Np, Gp, Wp, Bo, Bg, Rs, Bw, Boi, Bgi, Rsi, Swi, cw, cf, Pi):
    P = np.asarray(P, float); Np = np.asarray(Np, float); Gp = np.asarray(Gp, float)
    Wp = np.asarray(Wp, float); Bo = np.asarray(Bo, float); Bg = np.asarray(Bg, float); Rs = np.asarray(Rs, float)
    dP = Pi - P
    Rp = np.where(Np > 0, Gp / Np, 0.0)
    F   = Np * (Bo + (Rp - Rs) * Bg) + Wp * Bw           # underground withdrawal (RB)
    Eo  = (Bo - Boi) + (Rsi - Rs) * Bg                   # oil + dissolved-gas expansion
    Efw = Boi * (cw * Swi + cf) * dP / (1.0 - Swi)       # rock + connate-water expansion
    Eg  = Boi / Bgi * (Bg - Bgi)                         # gas-cap expansion (per unit m)
    return F, Eo, Eg, Efw, Rp, dP


def ooip_through_origin(x, F):
    x = np.asarray(x, float); F = np.asarray(F, float)
    N = np.sum(x * F) / np.sum(x * x)                    # least-squares slope through origin
    ss_res = np.sum((F - N * x) ** 2)
    ss_tot = np.sum((F - np.mean(F)) ** 2)
    r2 = 1.0 - ss_res / ss_tot
    return N, r2


# ── Canonical undersaturated dataset (OML 58, above the bubble point) ────
# Self-consistent: F = N * (Eo + Efw) with N = 50,000,000 STB, R^2 ~= 1.0.
P_psi  = np.array([4000.0, 3800.0, 3600.0, 3400.0, 3200.0, 3000.0])
Np_stb = np.array([0.0, 192666.0, 384411.0, 575243.0, 765167.0, 954191.0])
Bo     = np.array([1.31000, 1.31314, 1.31629, 1.31943, 1.32258, 1.32572])  # RISES as P drops
Rs     = np.full(6, 600.0)            # constant above the bubble point
Bg     = np.full(6, 0.00090)          # cancels above Pb (Rp - Rs = 0); present for the signature
Bw     = 1.02
Wp_stb = np.zeros(6)
Gp_scf = Np_stb * 600.0               # Gp = Np * Rsi above Pb
Boi, Bgi, Rsi, Swi, cw, cf, Pi = 1.31000, 0.00087, 600.0, 0.22, 3.2e-6, 5.0e-6, 4000.0

# Base inputs the tornado fans out from (+/-20% each).
CF, CW, SWI, BOI = cf, cw, Swi, Boi
PCT = 0.20


def ooip_for_params(cf, cw, swi, boi):
    """Havlena-Odeh OOIP (STB) for the canonical history with these inputs."""
    F, Eo, _, Efw, _, _ = calculate_mbe_terms(
        P_psi, Np_stb, Gp_scf, Wp_stb, Bo, Bg, Rs, Bw,
        boi, Bgi, Rsi, swi, cw, cf, Pi)
    x = (Eo + Efw)[1:]          # drop t=0 (Eo + Efw = 0 there)
    Fv = F[1:]
    N, _r2 = ooip_through_origin(x, Fv)
    return float(N)


def sensitivity(base_params):
    """Map each param -> (N_low, N_high, swing) for a +/-20% one-at-a-time sweep."""
    out = {}
    for name in ("cf", "cw", "swi", "boi"):
        lo = dict(base_params)
        hi = dict(base_params)
        lo[name] = base_params[name] * (1.0 - PCT)
        hi[name] = base_params[name] * (1.0 + PCT)
        n_low = ooip_for_params(lo["cf"], lo["cw"], lo["swi"], lo["boi"])
        n_high = ooip_for_params(hi["cf"], hi["cw"], hi["swi"], hi["boi"])
        out[name] = (n_low, n_high, abs(n_high - n_low))
    return out


base_params = {"cf": CF, "cw": CW, "swi": SWI, "boi": BOI}
tornado = sensitivity(base_params)

base_ooip = ooip_for_params(CF, CW, SWI, BOI)
print(f"base OOIP = {base_ooip:,.0f} STB")
order = sorted(tornado, key=lambda k: tornado[k][2], reverse=True)
for k in order:
    lo, hi, sw = tornado[k]
    print(f"  {k:4s}: low={lo:,.0f}  high={hi:,.0f}  swing={sw:,.0f}")

# ── Tornado chart: barh per param, widest swing at the top ───────────────
fig, ax = plt.subplots(figsize=(9, 5))
for i, k in enumerate(reversed(order)):          # widest plotted last -> top
    lo, hi, sw = tornado[k]
    left = min(lo, hi)
    width = abs(hi - lo)
    ax.barh(i, width=width, left=left, color="#4682B4", edgecolor="k")
ax.set_yticks(range(len(order)))
ax.set_yticklabels(list(reversed(order)))
ax.axvline(base_ooip, color="k", lw=1.0, ls="--", label="base OOIP")
ax.set_xlabel("OOIP (STB)")
ax.set_title("OOIP sensitivity tornado - OML 58")
ax.legend(loc="lower right")
plt.tight_layout()
plt.show()

import numpy as np
from scipy.optimize import brentq


# ── Verified nodal choke model (do not edit) ─────────────────────────────
# Field-realistic Niger Delta single well. The book's bare choke equation only
# tells you how much a bean can pass; the IPR supplies the other half of the
# operating point. These helpers and constants are the verified model - use them
# exactly as given; do not re-derive the physics.
CD = 0.85            # discharge coefficient (book value)
RHO = 53.0           # oil density, lb/ft3
GC = 32.174          # gravitational constant, lbm-ft/(lbf-s^2)
P_RES = 1500.0       # pressure feeding the choke, psi
P_UP = 600.0         # upstream-of-choke / tubing-head pressure, psi
P_DOWN_MIN = 100.0   # separator minimum operating pressure, psi
J_IPR = 2.0          # productivity index, STB/d per psi of drawdown vs P_down


def choke_area_ft2(d_in):
    """Choke flow area, ft2, for a bean diameter in inches."""
    return np.pi / 4.0 * (d_in / 12.0) ** 2


def q_choke(d_in, p_down):
    """STB/d the choke can pass at downstream pressure p_down (psi)."""
    dP_psi = P_UP - p_down
    if dP_psi <= 0:
        return 0.0
    v = np.sqrt(2.0 * GC * dP_psi * 144.0 / RHO)     # ft/s (144 = psi -> lbf/ft2)
    return CD * choke_area_ft2(d_in) * v * 86400.0 / 5.615  # ft3/s -> STB/d


def q_ipr(p_down):
    """Well supply (IPR), STB/d, at downstream pressure p_down (psi)."""
    return J_IPR * (P_RES - p_down)


def optimize_choke(p_down_min):
    """Smallest bean that passes the IPR-limited rate at the separator floor.

    The optimal operating point holds downstream pressure at its floor
    p_down_min (max IPR drawdown), giving q_opt = q_ipr(p_down_min). Find the
    MINIMUM choke diameter d_opt whose capacity q_choke(d, p_down_min) >= q_opt
    (use scipy.optimize.brentq on q_choke(d, p_down_min) - q_opt over
    d in [0.05, 5.0]). Return (d_opt, q_opt) with q_opt in STB/d and d_opt in
    inches.
    """
    # TODO: q_opt = q_ipr(p_down_min)
    # TODO: f = lambda d: q_choke(d, p_down_min) - q_opt
    # TODO: d_opt = brentq(f, 0.05, 5.0)
    # TODO: return d_opt, q_opt
    pass


# TODO: d_opt, q_opt = optimize_choke(P_DOWN_MIN)
d_opt = None
q_opt = None

print("optimal bean d_opt (in):", d_opt)
print("optimal rate q_opt (STB/d):", q_opt)

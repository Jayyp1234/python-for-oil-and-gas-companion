import numpy as np


# ── OML reservoir constants (do not edit) ────────────────────────────────
# Book Exercise 12.1: J = 12 STB/day/psi, reservoir pressure Pe = 3,800 psi.
J = 12.0             # productivity index, STB/day/psi
PE = 3800.0          # average reservoir pressure, psi
PB = 3200.0          # bubble point pressure, psi (linear model valid above Pb)


# ── Verified linear-IPR relation (do not edit the form) ──────────────────
# Straight-line inflow for an undersaturated reservoir, copied verbatim from
# the chapter:   qo = J * (Pe - Pwf)
def linear_ipr(Pe, J, Pwf_array):
    """Straight-line IPR for an undersaturated reservoir.

    Parameters
    ----------
    Pe : float
        Average reservoir pressure (psi).
    J : float
        Productivity index (STB/day/psi).
    Pwf_array : array-like
        Flowing bottomhole pressures (psi).

    Returns
    -------
    np.ndarray
        Oil rates qo = J * (Pe - Pwf) (STB/day), one per Pwf.
    """
    # TODO: convert Pwf_array to a float numpy array, e.g.
    #       Pwf = np.asarray(Pwf_array, dtype=float)
    # TODO: return J * (Pe - Pwf)
    pass


# Driver: evaluate the IPR at three drawdowns and read off the key rates.
PWF_TEST = np.array([2000.0, 1000.0, 0.0])

# TODO: q_test = linear_ipr(PE, J, PWF_TEST)
# TODO: q_at_2000 = float(q_test[0])
# TODO: q_at_1000 = float(q_test[1])
# TODO: q_at_zero = float(q_test[2])
# TODO: aof = float(q_at_zero)   # absolute open flow (Pwf = 0)
q_test = None
q_at_2000 = None
q_at_1000 = None
q_at_zero = None
aof = None

print("Rate at Pwf=2000 psi:", q_at_2000, "STB/day")
print("Rate at Pwf=1000 psi:", q_at_1000, "STB/day")
print("Rate at Pwf=0    psi:", q_at_zero, "STB/day")
print("Absolute open flow:  ", aof, "STB/day")

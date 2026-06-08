import numpy as np


# ── Verified composite IPR from the chapter (do not edit) ────────────────
def composite_ipr(Pe, Pb, J, Pwf_array):
    """
    Composite IPR: linear above bubble point, Vogel below.

    This is the standard approach when reservoir pressure
    exceeds the bubble point but flowing pressure may drop below it.
    """
    Pwf = np.asarray(Pwf_array)
    q = np.zeros_like(Pwf, dtype=float)

    # Rate at the bubble point (transition point)
    qb = J * (Pe - Pb)

    # Maximum rate using Vogel below bubble point
    qo_max = qb + J * Pb / 1.8

    for i, pw in enumerate(Pwf):
        if pw >= Pb:
            # Linear region (undersaturated)
            q[i] = J * (Pe - pw)
        else:
            # Vogel region (two-phase near wellbore)
            q[i] = qb + (qo_max - qb) * (1 - 0.2*(pw/Pb) - 0.8*(pw/Pb)**2)

    return q


# ── OML-127 well constants (verbatim from Exercise 12.3, do not edit) ─────
PE = 5000.0   # reservoir pressure, psi
PB = 3600.0   # bubble point, psi
J = 10.0      # productivity index, STB/day/psi


def transition_rate(Pe, Pb, J):
    """Oil rate at the bubble point where flow goes single-phase -> two-phase.

    This is the bubble-point rate qb = J * (Pe - Pb): everything above Pb is
    linear Darcy flow, everything below it bends into Vogel's two-phase curve.
    Return it as a float.
    """
    # TODO: qb = J * (Pe - Pb)
    # TODO: return float(qb)
    pass


# TODO: q_transition = transition_rate(PE, PB, J)
q_transition = None

# TODO: PWF_CURVE = np.linspace(0, PE, 300)
# TODO: q_curve = composite_ipr(PE, PB, J, PWF_CURVE)
q_curve = None

# TODO: qo_max = float(q_transition + J * PB / 1.8)
qo_max = None

# TODO: q_at_zero = float(composite_ipr(PE, PB, J, [0.0])[0])
q_at_zero = None

# TODO: q_above_pb = float(composite_ipr(PE, PB, J, [4000.0])[0])
q_above_pb = None

print("transition rate qb (STB/day):", q_transition)
print("absolute open flow qo_max (STB/day):", qo_max)
print("rate at Pwf=0 (STB/day):", q_at_zero)
print("rate at Pwf=4000 psi, linear region (STB/day):", q_above_pb)

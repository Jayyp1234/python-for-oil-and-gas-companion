import numpy as np


# ── Verified Vogel IPR (do not edit) ─────────────────────────────────────
def vogel_ipr(Pe, qo_max, Pwf_array):
    """
    Vogel's IPR for solution-gas drive reservoirs.

    Parameters
    ----------
    Pe : float
        Average reservoir pressure (psi).
    qo_max : float
        Absolute open flow potential (STB/day).
    Pwf_array : array-like
        Flowing bottomhole pressures (psi).

    Returns
    -------
    numpy.ndarray
        Oil flow rates (STB/day).
    """
    Pwf = np.asarray(Pwf_array)
    ratio = Pwf / Pe
    return qo_max * (1 - 0.2 * ratio - 0.8 * ratio**2)


# ── Book Exercise 12.2 constants (do not edit) ───────────────────────────
Q_TEST = 1200.0    # well-test oil rate, STB/day
PWF_TEST = 2400.0  # flowing bottomhole pressure at the test, psi
PE = 4200.0        # average reservoir pressure, psi
# Note: the bubble point equals PE (4200 psi), so the reservoir is SATURATED
# and Vogel's equation applies across the whole drawdown range.


def qo_max_from_test(Pe, q_test, pwf_test):
    """Back-solve Vogel's IPR for the absolute open flow potential qo_max.

    Vogel:  q_test / qo_max = 1 - 0.2*(pwf_test/Pe) - 0.8*(pwf_test/Pe)**2
    so      qo_max = q_test / (1 - 0.2*(pwf_test/Pe) - 0.8*(pwf_test/Pe)**2)
    """
    # TODO: ratio = pwf_test / Pe
    # TODO: return q_test / (1 - 0.2 * ratio - 0.8 * ratio**2)
    pass


# TODO: qo_max = qo_max_from_test(PE, Q_TEST, PWF_TEST)
qo_max = None

# TODO: PWF_CURVE = np.linspace(0, PE, 200)
# TODO: q_curve = vogel_ipr(PE, qo_max, PWF_CURVE)
q_curve = None

# TODO: q_at_zero = float(vogel_ipr(PE, qo_max, [0.0])[0])
q_at_zero = None

# TODO: q_at_half = float(vogel_ipr(PE, qo_max, [PE / 2])[0])
q_at_half = None

print("qo_max (STB/day):", qo_max)
print("q at Pwf=0 (STB/day):", q_at_zero)
print("q at Pwf=Pe/2 (STB/day):", q_at_half)

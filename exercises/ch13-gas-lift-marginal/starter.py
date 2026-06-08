import numpy as np


# ── Verified gas lift performance curve (do not edit) ────────────────────
def gas_lift_response(q_base, gas_inj, a, b):
    """
    Gas lift performance curve.

    Returns the total oil rate as a function of gas injection rate.
    The response follows a diminishing-returns curve:
        q_oil = q_base + a * gas_inj / (b + gas_inj)

    Parameters
    ----------
    q_base : float
        Natural flow rate without gas lift (STB/day).
    gas_inj : float
        Gas injection rate (Mscf/day).
    a : float
        Maximum incremental oil gain (STB/day).
    b : float
        Gas rate at half-maximum response (Mscf/day).
    """
    return q_base + a * gas_inj / (b + gas_inj)


# ── Single-well gas lift constants (do not edit) ─────────────────────────
Q_BASE = 300.0   # natural rate, STB/d
A_GAIN = 600.0   # max incremental oil, STB/d
B_HALF = 200.0   # half-response gas rate, Mscf/d
TEST_RATES = np.array([100.0, 300.0, 500.0, 1000.0, 2000.0])  # Mscf/d to evaluate
MARGINAL_THRESHOLD = 0.1  # STB per Mscf


def marginal_gain(gas_inj, a, b):
    """Return dq/dG = a*b / (b + gas_inj)**2  (STB per Mscf).

    Closed-form derivative of gas_lift_response; works on scalars and
    numpy arrays.
    """
    # TODO: return a * b / (b + gas_inj) ** 2
    pass


def gas_rate_at_marginal(target_marginal, a, b):
    """Return the injection rate G where dq/dG == target_marginal.

    Invert a*b/(b+G)**2 = target  ->  G = sqrt(a*b/target) - b.
    """
    # TODO: return np.sqrt(a * b / target_marginal) - b
    pass


# TODO: marginals = marginal_gain(TEST_RATES, A_GAIN, B_HALF)
# TODO: g_threshold = gas_rate_at_marginal(MARGINAL_THRESHOLD, A_GAIN, B_HALF)
marginals = None
g_threshold = None

print("marginal gains (STB/Mscf):", marginals)
print("gas rate at 0.1 STB/Mscf threshold:", g_threshold)

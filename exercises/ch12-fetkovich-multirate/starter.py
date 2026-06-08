import numpy as np


# ── Verified Fetkovich IPR model (do not edit) ───────────────────────────
def fetkovich_ipr(Pe, C, n, Pwf_array):
    """
    Fetkovich IPR model.

    Parameters
    ----------
    Pe : float
        Average reservoir pressure (psi).
    C : float
        Deliverability coefficient.
    n : float
        Deliverability exponent (0.5 to 1.0).
    Pwf_array : array-like
        Flowing bottomhole pressures (psi).

    Returns
    -------
    numpy.ndarray
        Flow rates (STB/day).
    """
    Pwf = np.asarray(Pwf_array)
    return C * (Pe**2 - Pwf**2)**n


# ── Multi-rate test data (verbatim from Exercise 12.4, do not edit) ───────
RATES = np.array([800.0, 1400.0, 2000.0, 2800.0])   # stabilized rates, STB/day
PWF = np.array([3200.0, 2600.0, 1900.0, 1000.0])    # flowing BHP, psi
PE = 3800.0                                          # reservoir pressure, psi


def fit_fetkovich(Pe, rates, pwf):
    """Fit Fetkovich C and n by linear least-squares in log-log space.

    The Fetkovich law q = C*(Pe**2 - Pwf**2)**n becomes a straight line in
    log10 space:  log10(q) = n*log10(Pe**2 - Pwf**2) + log10(C).
    The slope is n, the intercept is log10(C).

    Returns (C, n).
    """
    # TODO: x = np.log10(Pe**2 - pwf**2)
    # TODO: y = np.log10(rates)
    # TODO: n, logC = np.polyfit(x, y, 1)   # slope first, intercept second
    # TODO: C = 10**logC
    # TODO: return C, n
    pass


# TODO: C, n = fit_fetkovich(PE, RATES, PWF)
# TODO: C_fit = float(C)
# TODO: n_fit = float(n)
# TODO: aof = float(fetkovich_ipr(PE, C, n, [0.0])[0])
# TODO: q_fitted = fetkovich_ipr(PE, C, n, PWF)
C_fit = None
n_fit = None
aof = None
q_fitted = None

print("C_fit:", C_fit, "  n_fit:", n_fit)
print("AOF (STB/day):", aof)
print("fitted rates:", q_fitted)

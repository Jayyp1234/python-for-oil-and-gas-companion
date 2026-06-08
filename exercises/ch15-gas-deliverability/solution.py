import numpy as np


# ── OML-58 backpressure (flow-after-flow) test data (do not edit) ─────────
# From the book table: a shut-in reading plus four stabilized flow rates.
Q = [0.0, 1500.0, 3000.0, 4500.0, 6000.0]      # Mscf/d (first row is shut-in)
PWF = [3200.0, 3050.0, 2810.0, 2480.0, 2050.0]  # flowing BHP, psia
PE = 3200.0                                      # shut-in reservoir pressure, psia


def deliverability(q_test, Pwf_test, Pe):
    """Analyze a gas-well backpressure test two ways.

    Returns a dict with keys:
      'C', 'n'             -- backpressure: q = C*(Pe^2 - Pwf^2)^n
      'A', 'B'             -- Forchheimer: Pe^2 - Pwf^2 = A*q + B*q^2
      'AOF_bp', 'AOF_forch'-- Absolute Open Flow (Mscf/d) at Pwf = 14.7 psia
    Drop any zero-rate (shut-in) point before the log fit.
    """
    q = np.asarray(q_test, float)
    Pwf = np.asarray(Pwf_test, float)
    # drop the shut-in (zero-rate) point -- log10(0) is undefined
    mask = q > 0
    q = q[mask]
    Pwf = Pwf[mask]
    dP2 = Pe**2 - Pwf**2

    # Method 1: simplified backpressure equation
    # log10(q) = log10(C) + n * log10(Pe^2 - Pwf^2)
    coeffs = np.polyfit(np.log10(dP2), np.log10(q), 1)
    n = coeffs[0]
    C = 10**coeffs[1]
    AOF_bp = C * (Pe**2 - 14.7**2)**n

    # Method 2: Forchheimer (quadratic)
    # (Pe^2 - Pwf^2)/q = A + B*q
    ratio = dP2 / q
    coeffs_q = np.polyfit(q, ratio, 1)
    B = coeffs_q[0]
    A = coeffs_q[1]
    # AOF is the positive root of B*q^2 + A*q - (Pe^2 - 14.7^2) = 0
    AOF_forch = (-A + np.sqrt(A**2 + 4*B*(Pe**2 - 14.7**2))) / (2*B)

    return dict(C=C, n=n, A=A, B=B, AOF_bp=AOF_bp, AOF_forch=AOF_forch)


dd = deliverability(Q, PWF, PE)
aof_bp = dd['AOF_bp']
aof_forch = dd['AOF_forch']
n_exp = dd['n']

print("deliverability exponent n:", n_exp)
print("AOF (backpressure) Mscf/d:", aof_bp)
print("AOF (Forchheimer) Mscf/d:", aof_forch)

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
    # TODO: q = np.asarray(q_test, float); Pwf = np.asarray(Pwf_test, float)
    # TODO: drop the shut-in point -> mask = q > 0; q = q[mask]; Pwf = Pwf[mask]
    # TODO: dP2 = Pe**2 - Pwf**2
    # --- backpressure: log10(q) = log10(C) + n*log10(dP2) ---
    # TODO: coeffs = np.polyfit(np.log10(dP2), np.log10(q), 1)
    # TODO: n = coeffs[0]; C = 10**coeffs[1]
    # TODO: AOF_bp = C * (Pe**2 - 14.7**2)**n
    # --- Forchheimer: dP2/q = A + B*q ---
    # TODO: ratio = dP2 / q
    # TODO: coeffs_q = np.polyfit(q, ratio, 1)
    # TODO: B = coeffs_q[0]; A = coeffs_q[1]
    # TODO: AOF_forch = (-A + np.sqrt(A**2 + 4*B*(Pe**2 - 14.7**2))) / (2*B)
    # TODO: return dict(C=C, n=n, A=A, B=B, AOF_bp=AOF_bp, AOF_forch=AOF_forch)
    pass


# TODO: dd = deliverability(Q, PWF, PE)
# TODO: aof_bp = dd['AOF_bp']
# TODO: aof_forch = dd['AOF_forch']
# TODO: n_exp = dd['n']
dd = None
aof_bp = None
aof_forch = None
n_exp = None

print("deliverability exponent n:", n_exp)
print("AOF (backpressure) Mscf/d:", aof_bp)
print("AOF (Forchheimer) Mscf/d:", aof_forch)

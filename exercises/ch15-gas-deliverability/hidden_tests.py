import numpy as np


# ── Synthetic-parameter recovery: defeat any hardcoded answer ───────────
# Plant KNOWN deliverability parameters, generate a test the visible cases never
# used, and assert deliverability() recovers C_true and n_true. A function that
# returns the OML-58 constants cannot pass this.
_C_true = 0.04
_n_true = 0.85
_Pe_syn = 3500.0
_Pwf_syn = np.array([3400.0, 3200.0, 2900.0, 2500.0])
_q_syn = _C_true * (_Pe_syn**2 - _Pwf_syn**2)**_n_true
# prepend a shut-in row to confirm the zero-rate point really is dropped
_q_full = np.concatenate([[0.0], _q_syn])
_Pwf_full = np.concatenate([[_Pe_syn], _Pwf_syn])

_syn = deliverability(_q_full, _Pwf_full, _Pe_syn)
expect(_syn["n"], _n_true, tol={"abs": 0.01},
       name="recovers planted exponent n = 0.85 from synthetic data",
       hint="If you didn't drop the (0, Pe) row, log10(0) breaks the fit.")
expect(_syn["C"], _C_true, tol={"rel": 1e-2},
       name="recovers planted coefficient C = 0.04 from synthetic data")


# ── Independent recompute (does NOT call deliverability) ────────────────
# Redo both fits from scratch on the original OML-58 data and match.
_Q = np.array([0.0, 1500.0, 3000.0, 4500.0, 6000.0])
_PWF = np.array([3200.0, 3050.0, 2810.0, 2480.0, 2050.0])
_PE = 3200.0
_m = _Q > 0
_q = _Q[_m]
_pwf = _PWF[_m]
_dP2 = _PE**2 - _pwf**2

# backpressure: closed-form least squares on log-log
_cf = np.polyfit(np.log10(_dP2), np.log10(_q), 1)
_n_ref = _cf[0]
_C_ref = 10**_cf[1]

# Forchheimer: least squares of ratio = A + B*q built by hand (normal equations)
_ratio = _dP2 / _q
_xbar = _q.mean()
_ybar = _ratio.mean()
_B_ref = np.sum((_q - _xbar) * (_ratio - _ybar)) / np.sum((_q - _xbar)**2)
_A_ref = _ybar - _B_ref * _xbar
_aof_forch_ref = (-_A_ref + np.sqrt(_A_ref**2 + 4*_B_ref*(_PE**2 - 14.7**2))) / (2*_B_ref)
_aof_bp_ref = _C_ref * (_PE**2 - 14.7**2)**_n_ref

expect(dd["n"], _n_ref, tol={"rel": 1e-4},
       name="n matches an independent log-log least-squares fit")
expect(dd["C"], _C_ref, tol={"rel": 1e-4},
       name="C matches an independent log-log least-squares fit")
expect(dd["A"], _A_ref, tol={"rel": 1e-4},
       name="Forchheimer A matches an independent normal-equations solve")
expect(dd["B"], _B_ref, tol={"rel": 1e-4},
       name="Forchheimer B matches an independent normal-equations solve")
expect(dd["AOF_bp"], _aof_bp_ref, tol={"rel": 1e-4},
       name="backpressure AOF matches the independent recompute")
expect(dd["AOF_forch"], _aof_forch_ref, tol={"rel": 1e-4},
       name="Forchheimer AOF matches the independent recompute")


# ── Physical-relationship anchors ───────────────────────────────────────
# 1) Open flow exceeds any tested rate -- AOF is an extrapolation past the data.
expect_true(dd["AOF_bp"] > float(_Q.max()),
            name="AOF_bp exceeds the maximum tested rate (open-flow extrapolation)")

# 2) Forchheimer is MORE CONSERVATIVE: it accounts for turbulent (non-Darcy) loss.
expect_true(dd["AOF_forch"] < dd["AOF_bp"],
            name="Forchheimer AOF < backpressure AOF (turbulence reduces deliverability)")

# 3) Turbulence resistance is physically positive.
expect_true(dd["B"] > 0,
            name="Forchheimer B > 0 (non-Darcy resistance is positive)")

# 4) Every measured test point lies on its own fitted IPR.
_C = dd["C"]; _n = dd["n"]
for _qi, _pwfi in zip(_q, _pwf):
    _qhat = _C * (_PE**2 - _pwfi**2)**_n
    expect(_qhat, _qi, tol={"rel": 5e-2},
           name=f"fitted IPR reproduces the test rate at Pwf={_pwfi:.0f} psia",
           hint="C*(Pe^2 - Pwf_i^2)^n should recover q_i for each test point.")

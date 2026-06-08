import numpy as np

# --- Independent recompute of Larionov on the actual log (definitional). ---
_igr_chk = np.clip(
    (logs["GR"].values - logs["GR"].quantile(0.05))
    / (logs["GR"].quantile(0.95) - logs["GR"].quantile(0.05)),
    0.0, 1.0,
)
_lar_chk = np.clip(0.083 * (2.0 ** (3.7 * _igr_chk) - 1.0), 0.0, 1.0)
expect_true(bool(np.allclose(np.asarray(vshale_larionov(_igr_chk)), _lar_chk, atol=1e-9)),
            name="vshale_larionov matches independent recompute on the log",
            hint="Vsh = 0.083*(2**(3.7*IGR) - 1), clipped 0..1, applied elementwise.")

# --- Fresh independent endpoints / inputs (a hardcoded answer fails here). ---
_gr_fresh = np.array([45.0, 60.0, 80.0, 110.0, 30.0])
_clean, _shale = 40.0, 105.0
_igr_fresh = igr(_gr_fresh, _clean, _shale)
_igr_expect = np.clip((_gr_fresh - _clean) / (_shale - _clean), 0.0, 1.0)
expect_true(bool(np.allclose(np.asarray(_igr_fresh), _igr_expect, atol=1e-9)),
            name="igr recomputed on fresh GR values")

_lar_fresh = vshale_larionov(_igr_fresh)
_lar_fresh_expect = np.clip(0.083 * (2.0 ** (3.7 * _igr_expect) - 1.0), 0.0, 1.0)
expect_true(bool(np.allclose(np.asarray(_lar_fresh), _lar_fresh_expect, atol=1e-9)),
            name="vshale_larionov recomputed on fresh inputs")

# --- vshale_linear is the identity on the index. ---
expect_true(bool(np.allclose(np.asarray(vshale_linear(_igr_fresh)), _igr_fresh, atol=1e-12)),
            name="vshale_linear returns the index unchanged")

# --- Larionov <= linear strictly inside the open interval (mid-range gain). ---
_mid = np.array([0.25, 0.5, 0.75])
expect_true(bool(np.all(vshale_larionov(_mid) < vshale_linear(_mid) - 1e-6)),
            name="Larionov strictly below linear in the mid-range (less shale)")

# --- Physically meaningful: the OIL PAY sand (7400-7600) reads cleaner. ---
_pay = (logs["DEPTH"].values >= 7400.0) & (logs["DEPTH"].values < 7600.0)
expect_true(bool(vsh_larionov_log[_pay].mean() < vsh_linear_log[_pay].mean()),
            name="pay sand: mean Larionov Vsh < mean linear Vsh")
# The clean pay sand should be low-shale under Larionov.
expect_true(bool(vsh_larionov_log[_pay].mean() < 0.20),
            name="pay sand Larionov Vsh stays low (clean sand)")

# --- Output is bounded and clipped both ways. ---
_extreme = np.array([-0.5, 0.0, 0.5, 1.0, 1.5])
_v = np.asarray(vshale_larionov(_extreme))
expect_true(bool(np.all(_v >= 0.0) and np.all(_v <= 1.0)),
            name="Larionov output clipped to 0..1")

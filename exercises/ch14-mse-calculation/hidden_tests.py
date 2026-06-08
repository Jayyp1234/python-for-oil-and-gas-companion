import math
import numpy as np


# ── (a) FRESH inputs the visible tests never used + independent recompute ─
# Different bit size (12.25"), fresh T/RPM/WOB/ROP. Recompute the Teale MSE
# from scratch WITHOUT calling compute_mse. This catches a missing or wrong
# klbf->lbf conversion in mse_profile (WOB in klbf must become lbf).
_T, _RPM, _WOB_KLBF, _ROP, _DB = 5000.0, 100.0, 30.0, 25.0, 12.25
_rot = 480 * _T * _RPM / (_DB**2 * _ROP)
_wob_term = 4 * (_WOB_KLBF * 1000.0) / (math.pi * _DB**2)
_ref = _rot + _wob_term
expect(float(mse_profile([_T], [_RPM], [_WOB_KLBF], [_ROP], db=_DB)[0]), _ref,
       tol={"rel": 1e-6},
       name="fresh scalar (Db=12.25) matches an independent Teale recompute",
       hint="mse_profile must multiply WOB klbf by 1000 before compute_mse.")

# ── (b)(i) MSE is inversely proportional to ROP ─────────────────────────
# Doubling ROP at fixed T,RPM,WOB roughly halves the dominant rotary term,
# so the slower bit (ROP=20) must report a higher MSE than the fast one.
expect_true(
    float(mse_profile([4000], [120], [25], [20])[0])
    > float(mse_profile([4000], [120], [25], [40])[0]),
    name="lower ROP -> higher MSE (rotary term ~ 1/ROP)",
    hint="A stalled bit at low ROP grinds and spikes MSE.")

# ── (b)(ii) MSE rotary term scales linearly with torque ─────────────────
# Subtract the (rate-independent) WOB term, recomputed from scratch, then
# the remaining rotary energy must double when torque doubles.
_DBc = 8.5
_wob_const = 4 * (25.0 * 1000.0) / (math.pi * _DBc**2)
_mse_T8000 = float(mse_profile([8000], [120], [25], [40])[0])
_mse_T4000 = float(mse_profile([4000], [120], [25], [40])[0])
expect(_mse_T8000 - _wob_const, 2.0 * (_mse_T4000 - _wob_const),
       tol={"rel": 1e-6},
       name="rotary term doubles when torque doubles (linear in T)")

# ── (b)(iii) flag_inefficient: factor=3 is a STRICT subset of factor=2 ──
# A lower threshold can only flag more (or equal) cells, never fewer.
_m3 = np.asarray(flag_inefficient(mse_arr, ccs_arr, 3.0))
_m2 = np.asarray(flag_inefficient(mse_arr, ccs_arr, 2.0))
expect_true(int(_m2.sum()) >= int(_m3.sum()),
            name="factor=2 flags at least as many cells as factor=3")
expect_true(bool(np.all(_m3 <= _m2)),
            name="every factor=3 flag is also a factor=2 flag (strict subset)")

# ── (c) Defeat hardcoding: fresh 5-row array, element-wise independent recompute
_t = np.array([2500.0, 6000.0, 9000.0, 11000.0, 3300.0])
_r = np.array([95.0, 110.0, 135.0, 148.0, 100.0])
_w_klbf = np.array([19.0, 27.0, 33.0, 39.0, 22.0])
_rop = np.array([18.0, 35.0, 60.0, 85.0, 22.0])
_db = 9.875
# Independent Teale MSE (no compute_mse call), WOB converted klbf -> lbf:
_rot_arr = 480 * _t * _r / (_db**2 * _rop)
_wob_arr = 4 * (_w_klbf * 1000.0) / (np.pi * _db**2)
_ref_arr = _rot_arr + _wob_arr
_got_arr = np.asarray(mse_profile(_t, _r, _w_klbf, _rop, db=_db), dtype=float)
expect_true(_got_arr.shape == (5,),
            name="mse_profile returns one value per input row")
expect_true(np.allclose(_got_arr, _ref_arr, rtol=1e-6),
            name="5-row array matches the from-scratch Teale recompute",
            hint="A hardcoded constant cannot match an element-wise recompute.")

# ── flag_inefficient threshold is exactly mse > factor*ccs ──────────────
_mse_t = np.array([10000.0, 30000.0, 50000.0])
_ccs_t = np.array([10000.0, 10000.0, 10000.0])  # factor*ccs at f=3 -> 30000
_mask_t = np.asarray(flag_inefficient(_mse_t, _ccs_t, 3.0))
expect_true(_mask_t.tolist() == [False, False, True],
            name="flag_inefficient uses a strict > factor*ccs comparison",
            hint="At factor=3, mse must exceed 3*ccs (30000); 30000 itself is not flagged.")

import numpy as np


# ── harmonic_T must MATCH the simulator's own internal transmissibility ──
# This proves the learner's recompute is the real throttle the solver uses,
# not an arbitrary formula that happens to land near 3.727.
_res = Reservoir1D(NX, LENGTH_FT, WIDTH_FT, HEIGHT_FT, k_field,
                   PHI, CT_PSI, MU_CP, PI_PSI, Bo=BO)
expect(harmonic_T(k_field, STREAK_START - 1, STREAK_START),
       float(_res._T(STREAK_START - 1, STREAK_START)),
       tol={"rel": 1e-9},
       name="harmonic_T equals the simulator's internal boundary transmissibility")
# Harmonic mean sits next to the LOW value, far below the arithmetic mean.
_kh = 2 * K_SAND * K_STREAK / (K_SAND + K_STREAK)
expect_true(_kh < 2.0 * K_STREAK,
            name="harmonic kh of 200|10 md is near the 10 md value, not the ~105 average",
            hint="2*ki*kj/(ki+kj) is dominated by the smaller permeability.")


# ── A UNIFORM field has NO localized drop (defeats a hardcoded ratio) ────
# With the streak removed, an equal span anywhere drops the SAME amount, so the
# steep gradient is caused by the heterogeneity, not by where the cells sit.
_p_uniform = run_hetero(np.full(NX, K_SAND))
expect(dp_across(_p_uniform, STREAK_START, STREAK_END),
       dp_across(_p_uniform, SAND_LO, SAND_HI),
       tol={"rel": 0.05},
       name="uniform field: streak-span and sand-span drops are equal (no localized drop)")
expect_true(dp_across(p_final, STREAK_START, STREAK_END)
            > 5.0 * dp_across(_p_uniform, STREAK_START, STREAK_END),
            name="adding the streak multiplies the drop across that span",
            hint="The same five cells go from clean sand to a tight baffle.")


# ── FRESH streak: different location, width and k (defeats hardcoding) ────
# Re-run run_hetero / dp_across with an independently built field. A pinned dict
# of numbers cannot satisfy this.
def _build_fresh():
    k = np.full(NX, K_SAND, float)
    k[30:34] = 5.0           # 4-cell, 5 md streak elsewhere in the grid
    return k


_kf = _build_fresh()
_pf = run_hetero(_kf)
_ds = dp_across(_pf, 30, 34)
_dn = dp_across(_pf, 8, 12)
expect(len(_pf), NX, name="fresh run returns one pressure per cell")
expect_true(np.all(np.isfinite(_pf)), name="fresh run completed (all finite)")
expect_true(_ds > 10.0 * _dn,
            name="fresh streak: drop across the streak is >10x an equal sand span",
            hint="The localized-drop result holds for any low-k streak, anywhere.")
# The peak per-cell gradient lands ON the fresh streak, nowhere else.
_grad = np.abs(np.diff(_pf))
expect_true(30 <= int(np.argmax(_grad)) <= 33,
            name="fresh field: steepest per-cell gradient sits inside the streak",
            hint="Lowest transmissibility -> largest pressure gradient.")
# Fresh harmonic_T also matches the solver's internal value at its boundary.
_resf = Reservoir1D(NX, LENGTH_FT, WIDTH_FT, HEIGHT_FT, _kf,
                    PHI, CT_PSI, MU_CP, PI_PSI, Bo=BO)
expect(harmonic_T(_kf, 29, 30), float(_resf._T(29, 30)), tol={"rel": 1e-9},
       name="fresh field: harmonic_T matches the solver at its streak boundary")


# ── Physical-relationship anchors on the base-case profile ───────────────
# 1) Pressure is monotonically non-increasing from injector (cell 0) to
#    producer (cell NX-1) - flow runs one way and only loses head.
expect_true(np.all(np.diff(p_final) <= 1e-6),
            name="pressure is monotonically non-increasing from injector to producer",
            hint="In a single line drive, pressure only falls along the flow path.")
expect_true(p_final[0] > p_final[-1],
            name="injector-end pressure exceeds producer-end pressure")

# 2) The single steepest cell-to-cell gradient must sit at the streak entry,
#    not in the open sand.
_grad0 = np.abs(np.diff(p_final))
expect_true(STREAK_START - 1 <= int(np.argmax(_grad0)) <= STREAK_END - 1,
            name="base case: steepest gradient is at/inside the streak, not the sand")

# 3) dp_across is a symmetric absolute drop (order of indices must not matter).
expect(dp_across(p_final, STREAK_END, STREAK_START),
       dp_across(p_final, STREAK_START, STREAK_END),
       tol={"rel": 1e-9},
       name="dp_across returns the same magnitude regardless of index order")

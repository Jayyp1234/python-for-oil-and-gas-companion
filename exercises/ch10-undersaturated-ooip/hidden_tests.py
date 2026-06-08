ooip_stb, r2 = result

# ── Independent recompute of N via the slope-through-origin formula ──────────
# Rebuild F and (Eo + Efw) from the raw arrays, skip t = 0, and form the
# least-squares slope by hand. A hardcoded (50e6, 1.0) cannot pass this.
_F, _Eo, _Eg, _Efw, _Rp, _dP = calculate_mbe_terms(
    P_psi, Np_stb, Gp_scf, Wp_stb, Bo, Bg, Rs, Bw, Boi, Bgi, Rsi, Swi, cw, cf, Pi
)
_x = (_Eo + _Efw)[1:]
_Fs = _F[1:]
_N_ref = float(np.sum(_x * _Fs) / np.sum(_x * _x))
expect(ooip_stb, _N_ref, tol={"rel": 1e-4},
       name="OOIP matches an independent slope-through-origin recompute")

# R^2 recomputed independently from the same skipped series.
_ss_res = float(np.sum((_Fs - _N_ref * _x) ** 2))
_ss_tot = float(np.sum((_Fs - np.mean(_Fs)) ** 2))
_r2_ref = 1.0 - _ss_res / _ss_tot
expect(r2, _r2_ref, tol={"abs": 1e-9},
       name="R^2 matches an independent recompute")

# Physical anchor: if (Eo + Efw) is negative anywhere after t = 0, the Bo trend
# is wrong (the printed-textbook trap). Guard it explicitly.
expect_true(bool(np.all((_Eo + _Efw)[1:] > 0.0)),
            name="(Eo + Efw) > 0 at every produced step (Bo must rise above Pb)",
            hint="Above the bubble point Bo increases as pressure drops.")

# Drive-mechanism signature: F / (Eo + Efw) is essentially flat at N -> pure
# depletion drive (no aquifer, no gas cap).
_drive = _Fs / _x
expect(_drive, np.full_like(_drive, _N_ref), tol={"rel": 0.01},
       name="F / (Eo + Efw) is flat ~= N (depletion-drive signature)")


# ── FRESH undersaturated reservoir (independent inputs) ──────────────────────
# A different, self-consistent 30-MMSTB tank: build Np so that F = N * (Eo+Efw)
# exactly, then confirm estimate_ooip recovers N from data it has never seen.
_N_true = 30_000_000.0
_P2   = np.array([5000.0, 4800.0, 4600.0, 4400.0, 4200.0])
_Boi2 = 1.4500
_Bo2  = np.array([1.45000, 1.45500, 1.46000, 1.46500, 1.47000])  # rises as P drops
_Rsi2 = 750.0
_Rs2  = np.full(5, 750.0)
_Bg2  = np.full(5, 0.00080)
_Bw2  = 1.03
_Wp2  = np.zeros(5)
_Swi2, _cw2, _cf2, _Pi2 = 0.18, 3.0e-6, 4.5e-6, 5000.0
_Bgi2 = 0.00077

_dP2  = _Pi2 - _P2
_Eo2  = (_Bo2 - _Boi2) + (_Rsi2 - _Rs2) * _Bg2
_Efw2 = _Boi2 * (_cw2 * _Swi2 + _cf2) * _dP2 / (1.0 - _Swi2)
_x2   = _Eo2 + _Efw2
# Choose F so the line is exact: F = N * (Eo + Efw); above Pb F = Np * Bo, so
# Np = N * (Eo + Efw) / Bo. The t = 0 row stays at the origin.
_Np2  = _N_true * _x2 / _Bo2
_Np2[0] = 0.0
_Gp2  = _Np2 * _Rsi2

_ooip2, _r2_2 = estimate_ooip(
    _P2, _Np2, _Gp2, _Wp2, _Bo2, _Bg2, _Rs2, _Bw2,
    _Boi2, _Bgi2, _Rsi2, _Swi2, _cw2, _cf2, _Pi2
)
expect(_ooip2, _N_true, tol={"rel": 1e-4},
       name="fresh reservoir: estimate_ooip recovers the planted 30-MMSTB N")
expect_true(_r2_2 > 0.999,
            name="fresh reservoir: R^2 > 0.999 on an exact straight line")

# The t = 0 row really is on the origin (F0 = 0 and x0 = 0): dropping it must
# not change the slope. Confirm the learner skipped it rather than fitting it.
_x2_all = _x2.copy()
_F2_all = _Np2 * _Bo2  # above Pb
expect(_F2_all[0], 0.0, tol={"abs": 1e-9},
       name="fresh reservoir t = 0 row sits on the origin (F = 0)")
expect(_x2_all[0], 0.0, tol={"abs": 1e-9},
       name="fresh reservoir t = 0 row sits on the origin (Eo + Efw = 0)")


# ── Anchored linearity check on the D-Block fit ──────────────────────────────
# Doubling every produced Np doubles F at each step; the OOIP slope is unchanged
# (same x, twice the F at twice the production would change N - instead scale
# BOTH consistently). Here we verify the slope is invariant to the unit of N by
# scaling the planted volume: a 2x tank with 2x Np must report 2x OOIP.
_ooip2x, _ = estimate_ooip(
    _P2, 2.0 * _Np2, 2.0 * _Gp2, _Wp2, _Bo2, _Bg2, _Rs2, _Bw2,
    _Boi2, _Bgi2, _Rsi2, _Swi2, _cw2, _cf2, _Pi2
)
expect(_ooip2x, 2.0 * _ooip2, tol={"rel": 1e-4},
       name="doubling produced volumes doubles the estimated OOIP",
       hint="F is linear in Np; the through-origin slope scales with it.")

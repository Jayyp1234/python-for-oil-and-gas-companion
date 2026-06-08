# ── recovery_factor on FRESH numbers (defeats a hardcoded fraction) ──────
# Plain divide must hold for arbitrary inputs, not just the OD-12 values.
expect(recovery_factor(1.0, 4.0), 0.25, tol={"rel": 1e-12},
       name="recovery_factor(1, 4) = 0.25")
expect(recovery_factor(3_000_000.0, 75_000_000.0), 0.04, tol={"rel": 1e-9},
       name="recovery_factor(3e6, 75e6) = 0.04")
expect(recovery_factor(8_250_000.0, 25_000_000.0), 0.33, tol={"rel": 1e-9},
       name="recovery_factor(8.25e6, 25e6) = 0.33 (water-drive territory)")

# Fully independent recompute of OOIP from the raw MBE terms (no estimate_ooip).
_F, _Eo, _Eg, _Efw, _Rp, _dP = calculate_mbe_terms(
    P_psi, Np_stb, Gp_scf, Wp_stb, Bo, Bg, Rs, Bw,
    Boi, Bgi, Rsi, Swi, cw, cf, Pi)
_x = _Eo + _Efw
_N_ref, _r2_ref = ooip_through_origin(_x[1:], _F[1:])
expect(ooip_stb, _N_ref, tol={"rel": 1e-9},
       name="ooip_stb matches an independent Havlena-Odeh recompute")
expect(estimate_ooip(), _N_ref, tol={"rel": 1e-9},
       name="estimate_ooip() reproduces the same slope")

# The straight line is essentially perfect - pure depletion, self-consistent data.
expect_true(_r2_ref > 0.999,
            name="Havlena-Odeh R^2 > 0.999 (clean straight line)")

# ── rf_now must be the divide, recomputed from the two reported numbers ──
expect(rf_now, np_last_stb / ooip_stb, tol={"rel": 1e-9},
       name="rf_now is exactly np_last_stb / ooip_stb (not a constant)")
expect(rf_now, 954191.0 / _N_ref, tol={"rel": 1e-6},
       name="rf_now = 954,191 / OOIP recompute")

# ── physical anchors on the MBE signature above the bubble point ─────────
# 1) Above Pb the gas term cancels, so F collapses to Np * Bo.
expect(_F[-1], Np_stb[-1] * Bo[-1], tol={"rel": 1e-9},
       name="above Pb, F = Np * Bo (gas term cancels)")
# 2) Eo is positive and rises as pressure drops (undersaturated oil expands).
expect_true(_Eo[1] > 0.0,
            name="Eo > 0 above the bubble point (oil expands as P drops)")
expect_true(_Eo[-1] > _Eo[1],
            name="Eo rises monotonically as pressure falls")
# 3) Pure depletion -> drive ratio F/(Eo+Efw) is ~constant ~= N.
_drive = _F[1:] / _x[1:]
expect_true(_drive.max() / _drive.min() < 1.02,
            name="F/(Eo+Efw) is flat within 2% - depletion drive",
            hint="A flat drive plot means the fitted OOIP explains the data.")
expect(float(np.mean(_drive)), _N_ref, tol={"rel": 0.01},
       name="mean drive ratio equals the fitted OOIP")

# 4) Sanity: depletion-drive RF sits well under the 5-20% ultimate band.
expect_true(rf_now < 0.05,
            name="current RF is far below the 5-20% depletion ceiling")

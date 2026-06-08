import numpy as np

# ── Independent recompute of ONE F/Et value (no trusting `ratios`) ───────
# Above Pb the gas term cancels, so F = Np * Bo on every row.
_F = Np_stb * Bo
_dP = Pi - P_psi
_Eo = (Bo - Boi) + (Rsi - Rs) * Bg
_Efw = Boi * (cw * Swi + cf) * _dP / (1.0 - Swi)
_Et = _Eo + _Efw
_ratios_ref = (_F / _Et)[1:]

# The runner's last step (P = 3000 psi) recomputed from scratch.
expect(float(ratios[-1]), float(_ratios_ref[-1]), tol={"rel": 1e-9},
       name="last F/Et matches an independent recompute",
       hint="Above Pb, F = Np * Bo and Et = Eo + Efw.")

# The whole array agrees with the recompute, element by element.
expect(np.asarray(ratios, float), _ratios_ref, tol={"rel": 1e-9},
       name="every F/Et matches the independent recompute")

# Confirm the gas term really does cancel: F == Np * Bo on the produced steps.
_F_full, _Eo_full, _, _Efw_full, _, _ = calculate_mbe_terms(
    P_psi, Np_stb, Gp_scf, Wp_stb, Bo, Bg, Rs, Bw, Boi, Bgi, Rsi, Swi, cw, cf, Pi
)
expect(np.asarray(_F_full, float), np.asarray(Np_stb * Bo, float), tol={"rel": 1e-9},
       name="above the bubble point F reduces to Np * Bo")

# ── Physical anchor: Eo > 0 and rising (undersaturated oil swells) ───────
expect_true(bool((_Eo_full[1:] > 0.0).all()),
            name="Eo is positive above Pb (oil expands as P drops)")
expect_true(bool((np.diff(_Eo_full) > 0.0).all()),
            name="Eo rises monotonically as pressure falls")

# ── Anchor: the flat F/Et level is the OOIP, ~50e6 STB, CoV tiny ─────────
expect(float(np.mean(_ratios_ref)), 50_000_000.0, tol={"rel": 0.01},
       name="mean F/Et anchors on the 50,000,000 STB OOIP")
expect_true(float(np.std(_ratios_ref) / np.mean(_ratios_ref)) < 0.001,
            name="F/Et coefficient of variation is < 0.001 (essentially flat)")

# ── Adversarial: diagnose() must NOT just hardcode "depletion" ───────────
# Forge a WATER-DRIVE signature: leave Et alone but inflate withdrawal F over
# time (an unmodelled aquifer makes apparent N = F/Et climb). We do this by
# feeding a Bw-weighted Wp history so F rises faster than expansion explains.
_Wp_aq = np.array([0.0, 60000.0, 160000.0, 320000.0, 560000.0, 900000.0])
_r_wd, _lab_wd = diagnose(
    P_psi, Np_stb, Gp_scf, _Wp_aq, Bo, Bg, Rs, Bw,
    Boi, Bgi, Rsi, Swi, cw, cf, Pi,
)
expect_true(_r_wd[-1] > _r_wd[0],
            name="rising-withdrawal case has F/Et climbing")
expect(_lab_wd, "water drive",
       name="a rising F/Et is diagnosed as water drive",
       hint="If std/mean >= 0.02 and the ratio rises, it is not depletion.")

# Forge a GAS-CAP signature: a falling F/Et. Build a withdrawal history that
# decelerates so apparent N = F/Et declines step over step.
_Np_gc = np.array([0.0, 600000.0, 950000.0, 1180000.0, 1330000.0, 1430000.0])
_Gp_gc = _Np_gc * 600.0
_r_gc, _lab_gc = diagnose(
    P_psi, _Np_gc, _Gp_gc, Wp_stb, Bo, Bg, Rs, Bw,
    Boi, Bgi, Rsi, Swi, cw, cf, Pi,
)
expect_true(_r_gc[-1] < _r_gc[0],
            name="decelerating-withdrawal case has F/Et falling")
expect(_lab_gc, "gas cap",
       name="a falling F/Et is diagnosed as gas cap")

# ── The pure-depletion call still reads "depletion" via the function ─────
_r_dep, _lab_dep = diagnose(
    P_psi, Np_stb, Gp_scf, Wp_stb, Bo, Bg, Rs, Bw,
    Boi, Bgi, Rsi, Swi, cw, cf, Pi,
)
expect(_lab_dep, "depletion",
       name="the canonical OD-014 history is depletion drive")
expect(len(_r_dep), len(P_psi) - 1,
       name="diagnose drops the t=0 row")

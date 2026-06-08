import numpy as np

# ── Independent recompute of every term - a hardcoded dict cannot pass ────
_dP_ref  = Pi - P_psi
_Rp_ref  = np.where(Np_stb > 0, Gp_scf / Np_stb, 0.0)
_F_ref   = Np_stb * (Bo + (_Rp_ref - Rs) * Bg) + Wp_stb * Bw
_Eo_ref  = (Bo - Boi) + (Rsi - Rs) * Bg
_Efw_ref = Boi * (cw * Swi + cf) * _dP_ref / (1.0 - Swi)
_Eg_ref  = Boi / Bgi * (Bg - Bgi)

expect(np.asarray(terms["F"]),   _F_ref,   tol={"abs": 1e-6},
       name="F matches an independent withdrawal recompute")
expect(np.asarray(terms["Eo"]),  _Eo_ref,  tol={"abs": 1e-9},
       name="Eo matches an independent expansion recompute")
expect(np.asarray(terms["Efw"]), _Efw_ref, tol={"abs": 1e-12},
       name="Efw matches an independent rock+water recompute")
expect(np.asarray(terms["Eg"]),  _Eg_ref,  tol={"abs": 1e-12},
       name="Eg matches an independent gas-cap recompute")

# Above Pb the gas term cancels exactly: F is identical to Np*Bo.
expect(np.asarray(terms["F"]), Np_stb * Bo, tol={"abs": 1e-9},
       name="F == Np*Bo (gas term cancels above Pb)")

# ── Efw at the LAST step, recomputed from scratch (tol rel 1e-6) ──────────
_efw_last = Boi * (cw * Swi + cf) * (Pi - P_psi[-1]) / (1.0 - Swi)
expect(float(terms["Efw"][-1]), _efw_last, tol={"rel": 1e-6},
       name="Efw[-1] matches a from-scratch single-step recompute")

# ── Undersaturated-physics anchors ───────────────────────────────────────
# Eo is the (Bo - Boi) expansion, must be >= 0 everywhere and positive at end.
expect_true(bool(np.all(_Eo_ref >= -1e-12)),
            name="Eo is non-negative across the whole history")
expect_true(terms["Eo"][-1] > 0,
            name="Eo[-1] > 0 (oil has expanded above its initial Bo)")
expect_true(terms["Eo"][-1] > terms["Eo"][0],
            name="Eo grows from t0 to the last step")
# t0 sits at initial conditions: no withdrawal, no expansion.
expect(float(terms["F"][0]),   0.0, tol={"abs": 1e-9}, name="F[0] = 0 at initial pressure")
expect(float(terms["Eo"][0]),  0.0, tol={"abs": 1e-12}, name="Eo[0] = 0 at initial pressure")
expect(float(terms["Efw"][0]), 0.0, tol={"abs": 1e-12}, name="Efw[0] = 0 (dP = 0 at Pi)")

# ── Depletion-drive signature: F/(Eo+Efw) ~ constant ~ N = 50e6 STB ───────
_x = _Eo_ref[1:] + _Efw_ref[1:]
_N, _r2 = ooip_through_origin(_x, _F_ref[1:])
expect(_N, 50_000_000.0, tol={"rel": 0.01},
       name="OOIP through origin ~= 50,000,000 STB",
       hint="The data is self-consistent: F = N*(Eo+Efw) with N = 50 MMSTB.")
expect_true(_r2 > 0.999,
            name="straight-line fit R^2 > 0.999 (clean depletion drive)")
_drive_ratio = _F_ref[1:] / _x
expect_true(float(np.std(_drive_ratio) / np.mean(_drive_ratio)) < 0.01,
            name="F/(Eo+Efw) is flat -> depletion drive",
            hint="A flat Campbell/drive ratio means pure expansion drive.")

# ── dominant_drive_term flips correctly on a fresh, opposite case ─────────
# Here Eo is tiny and Efw large, so the rock/water term must win.
expect(dominant_drive_term(np.array([0.0, 0.001]), np.array([0.0, 0.02])), "Efw",
       name="dominant_drive_term picks Efw when rock+water expansion is larger")
expect(dominant_drive_term(np.array([0.0, 0.03]), np.array([0.0, 0.004])), "Eo",
       name="dominant_drive_term picks Eo when oil expansion is larger")
# OD-014 itself: Eo dominates the rock/water term at the last step.
expect_true(terms["Eo"][-1] > terms["Efw"][-1],
            name="Eo[-1] > Efw[-1] for the undersaturated OD-014 block")
expect(drive, "Eo", name="reported drive term is 'Eo' for OD-014")

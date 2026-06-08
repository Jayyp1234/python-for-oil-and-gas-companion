# ── Independent recompute of the OD-009 OOIP from the raw formula ────────
# Do NOT trust report["ooip"]: rebuild it so a hardcoded dict cannot pass.
_ooip_ref = 7758.0 * AREA_ACRES * H_FT * PHI * (1.0 - SW) / BO
expect(report["ooip"], _ooip_ref, tol={"abs": 1.0},
       name="OOIP matches an independent 7758-formula recompute")

_eur_vol_ref = _ooip_ref * RF
expect(report["eur_vol"], _eur_vol_ref, tol={"abs": 1.0},
       name="EUR_vol matches OOIP * RF recompute")

# ratio must be eur_dca / eur_vol, not a hardcoded constant.
expect(report["ratio"], report["eur_dca"] / report["eur_vol"], tol={"rel": 1e-9},
       name="ratio is exactly eur_dca / eur_vol")


# ── Call volumetric_ooip on a FRESH block (different rock & fluid) ────────
# Bigger, thicker, better rock with a lower Bo -> much larger OOIP.
_fresh_ooip = volumetric_ooip(320.0, 45.0, 0.22, 0.30, 1.35)
expect(_fresh_ooip, 7758.0 * 320.0 * 45.0 * 0.22 * (1.0 - 0.30) / 1.35,
       tol={"abs": 1.0},
       name="fresh-block OOIP matches the 7758 formula")
expect(_fresh_ooip, 12743808.0, tol={"abs": 1.0},
       name="fresh-block OOIP = 12,743,808 STB")

# volumetric_eur is a clean RF multiply on any OOIP.
expect(volumetric_eur(_fresh_ooip, 0.20), _fresh_ooip * 0.20, tol={"abs": 1e-6},
       name="volumetric_eur(ooip, 0.20) = ooip * 0.20")

# reconcile on the fresh block + a fresh DCA EUR returns a consistent dict.
_fresh = reconcile(320.0, 45.0, 0.22, 0.30, 1.35, 0.20, 3000000.0)
expect(_fresh["ooip"], _fresh_ooip, tol={"abs": 1.0},
       name="fresh reconcile ooip matches volumetric_ooip")
expect(_fresh["eur_vol"], _fresh_ooip * 0.20, tol={"abs": 1e-6},
       name="fresh reconcile eur_vol = ooip * rf")
expect(_fresh["eur_dca"], 3000000.0, tol={"abs": 1e-6},
       name="fresh reconcile carries eur_dca through unchanged")
expect(_fresh["ratio"], 3000000.0 / (_fresh_ooip * 0.20), tol={"rel": 1e-9},
       name="fresh reconcile ratio = eur_dca / eur_vol")


# ── Anchored physical relationships ──────────────────────────────────────
# 1) OOIP scales linearly with each rock input: double net pay -> double OOIP.
_thick = volumetric_ooip(AREA_ACRES, 2.0 * H_FT, PHI, SW, BO)
expect(_thick, 2.0 * report["ooip"], tol={"rel": 1e-9},
       name="doubling net pay doubles OOIP",
       hint="OOIP is linear in h_ft.")

# 2) Higher water saturation leaves less oil: more Sw -> less OOIP.
_wetter = volumetric_ooip(AREA_ACRES, H_FT, PHI, SW + 0.10, BO)
expect_true(_wetter < report["ooip"],
            name="raising Sw lowers OOIP",
            hint="Water occupies pore space that would otherwise hold oil.")

# 3) A higher recovery factor books more reserves from the same OOIP.
expect_true(volumetric_eur(report["ooip"], 0.25) > report["eur_vol"],
            name="a higher RF yields a higher volumetric EUR",
            hint="EUR_vol scales linearly with the recovery factor.")

import numpy as np


# ── Independent definitional recompute (do NOT call the user's functions) ──
# A hardcoded profile dict cannot survive this.
def _dead_ref(T_F, API):
    Y = 10 ** (3.0324 - 0.02023 * API)
    X = Y * T_F ** (-1.163)
    return 10 ** X - 1


def _live_ref(mu_od, Rs):
    A = 10.715 * (Rs + 100) ** (-0.515)
    B = 5.44 * (Rs + 150) ** (-0.338)
    return A * mu_od ** B


# Recompute every cell of the profile from the raw correlation.
for _api in (20, 32, 45):
    _d = _dead_ref(180.0, _api)
    _l = _live_ref(_d, 500.0)
    _r = (_d - _l) / _d * 100.0
    expect(profile[_api]["mu_dead_cp"], float(_d), tol={"abs": 1e-6},
           name=f"API {_api} mu_dead_cp matches independent recompute")
    expect(profile[_api]["mu_live_cp"], float(_l), tol={"abs": 1e-6},
           name=f"API {_api} mu_live_cp matches independent recompute")
    expect(profile[_api]["reduction_pct"], float(_r), tol={"abs": 1e-6},
           name=f"API {_api} reduction_pct matches independent recompute")

# Anchor on the heavy crude's dead-oil viscosity (≈ 9.266 cp at API 20).
expect(profile[20]["mu_dead_cp"], 9.26570, tol={"abs": 1e-2},
       name="API 20 dead-oil viscosity ≈ 9.27 cp")


# ── The author's function must agree when called with FRESH inputs ─────────
# Different API set, different T and Rs than the canonical profile.
_fresh = viscosity_by_api([18, 38], T_F=200.0, Rs=350.0)
expect(sorted(_fresh.keys()), [18, 38],
       name="viscosity_by_api honours the API list it is given")
for _api in (18, 38):
    _d = _dead_ref(200.0, _api)
    _l = _live_ref(_d, 350.0)
    expect(_fresh[_api]["mu_dead_cp"], float(_d), tol={"abs": 1e-6},
           name=f"fresh-input API {_api}: mu_dead_cp recomputed correctly")
    expect(_fresh[_api]["mu_live_cp"], float(_l), tol={"abs": 1e-6},
           name=f"fresh-input API {_api}: mu_live_cp recomputed correctly")

# reduction_pct definition holds on the fresh call too.
for _api in (18, 38):
    _e = _fresh[_api]
    _r = (_e["mu_dead_cp"] - _e["mu_live_cp"]) / _e["mu_dead_cp"] * 100.0
    expect(_e["reduction_pct"], _r, tol={"abs": 1e-6},
           name=f"fresh-input API {_api}: reduction_pct = (dead-live)/dead*100")


# ── Physical relationships, anchored ───────────────────────────────────────
# Dissolved gas thins the oil: live < dead for every crude.
for _api in (20, 32, 45):
    expect_true(profile[_api]["mu_live_cp"] < profile[_api]["mu_dead_cp"],
                name=f"gas reduces viscosity for API {_api} (live < dead)")

# Monotone fall-off with API on the canonical profile.
expect_true(
    profile[20]["mu_live_cp"] > profile[32]["mu_live_cp"] > profile[45]["mu_live_cp"],
    name="live viscosity strictly decreases with rising API")

# Headline anchor: the heavy 20° API barrel is far more viscous than the
# light 45° API barrel - by more than a factor of three.
expect_true(profile[20]["mu_live_cp"] > 3.0 * profile[45]["mu_live_cp"],
            name="API 20 live viscosity exceeds API 45 by a wide margin (>3x)",
            hint="At API 20 mu_live ≈ 1.54 cp; at API 45 ≈ 0.41 cp.")

import numpy as np

# The profile covers all three crudes.
expect(sorted(profile.keys()), [20, 32, 45],
       name="profile keyed by API 20, 32, 45")

# Each entry carries the three expected fields.
for _api in (20, 32, 45):
    _e = profile[_api]
    expect_true(
        {"mu_dead_cp", "mu_live_cp", "reduction_pct"} <= set(_e.keys()),
        name=f"API {_api} entry has mu_dead_cp, mu_live_cp, reduction_pct")

# Dissolved gas always cuts viscosity: live < dead for every crude.
for _api in (20, 32, 45):
    expect_true(profile[_api]["mu_live_cp"] < profile[_api]["mu_dead_cp"],
                name=f"API {_api}: live viscosity below dead viscosity",
                hint="Solution gas thins the oil, so mu_live_cp < mu_dead_cp.")

# Reduction percentage is a sensible fraction of the dead-oil value.
for _api in (20, 32, 45):
    _r = profile[_api]["reduction_pct"]
    expect_true(0.0 < _r < 100.0,
                name=f"API {_api}: reduction_pct within 0..100")

# Heaviest crude (20° API) is the most viscous, both dead and live.
expect_true(
    profile[20]["mu_dead_cp"] > profile[32]["mu_dead_cp"] > profile[45]["mu_dead_cp"],
    name="dead-oil viscosity falls as API rises (20 > 32 > 45)")
expect_true(
    profile[20]["mu_live_cp"] > profile[32]["mu_live_cp"] > profile[45]["mu_live_cp"],
    name="live-oil viscosity falls as API rises (20 > 32 > 45)")

# Anchor on the medium crude's live viscosity (~0.742 cp at API 32).
expect(profile[32]["mu_live_cp"], 0.74213, tol={"abs": 1e-3},
       name="API 32 live viscosity ≈ 0.742 cp")

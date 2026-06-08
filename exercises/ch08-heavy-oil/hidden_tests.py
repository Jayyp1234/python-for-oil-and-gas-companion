import numpy as np


# ── Independent definitional recompute (do NOT call the user's helper) ────
def _mu_od_ref(T_F, API):
    Y = 10 ** (3.0324 - 0.02023 * API)
    X = Y * T_F ** (-1.163)
    return 10 ** X - 1


# Recompute the heavy and light ends from scratch at T_F=150.
_ref_10 = _mu_od_ref(150.0, 10)   # ~97.19 cp
_ref_40 = _mu_od_ref(150.0, 40)   # ~2.11 cp
expect(visc_by_api[10], _ref_10, tol={"abs": 1e-6},
       name="mu_od(10 API) matches independent recompute")
expect(visc_by_api[40], _ref_40, tol={"abs": 1e-6},
       name="mu_od(40 API) matches independent recompute")

# Every entry must match the correlation exactly.
for _api in [10, 15, 20, 25, 30, 35, 40]:
    expect(visc_by_api[_api], _mu_od_ref(150.0, _api), tol={"abs": 1e-6},
           name=f"mu_od({_api} API) matches Beggs-Robinson")

# ── Call the user's function on FRESH inputs (defeats hardcoding) ─────────
# A different API fan at a different temperature.
_fresh = dead_visc_by_api([12, 22, 38], 200.0)
expect_true(isinstance(_fresh, dict) and sorted(_fresh.keys()) == [12, 22, 38],
            name="dead_visc_by_api echoes the requested API keys")
for _api in [12, 22, 38]:
    expect(_fresh[_api], _mu_od_ref(200.0, _api), tol={"abs": 1e-6},
           name=f"dead_visc_by_api({_api}, 200 F) matches recompute")

# Hotter reservoir thins the same crude.
expect_true(_fresh[12] < _mu_od_ref(150.0, 12),
            name="raising T from 150 to 200 F lowers mu_od for 12 API")

# ── first_api_below behaviour, anchored at the 100 cp practicality line ───
# At the hard 100 cp limit, even the 10 API tar (~97 cp) clears it.
expect(first_api_below(100.0, [10, 15, 20, 25, 30, 35, 40], 150.0), 10,
       name="100 cp practicality line lets the 10 API tar through")

# At the 50 cp cold-flow limit the 10 API (~97 cp) is excluded; 15 API passes.
expect(first_api_below(50.0, [10, 15, 20, 25, 30, 35, 40], 150.0), 15,
       name="50 cp cold-flow limit excludes 10 API, admits 15 API")

# A punishing 2.5 cp limit only the lightest crude (~2.11 cp) can meet.
expect(first_api_below(2.5, [10, 15, 20, 25, 30, 35, 40], 150.0), 40,
       name="2.5 cp limit only the 40 API light end can meet")

# No crude can clear an impossibly tight limit -> None.
expect(first_api_below(1.0, [10, 15, 20, 25, 30, 35, 40], 150.0), None,
       name="no crude clears a 1 cp limit -> None")

# Returns the LOWEST qualifying API even if api_list is unsorted.
expect(first_api_below(50.0, [40, 20, 15, 35, 10], 150.0), 15,
       name="first_api_below returns the lowest qualifying API (unsorted input)")

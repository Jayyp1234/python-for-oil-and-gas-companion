import numpy as np

# ── (a) RESPONDS to the econ argument -- a hardcoded dict cannot ─────────
# At a higher economic limit every well is closer to abandonment, so days fall.
_hi = days_of_inventory(KPIS, econ=300.0)
expect_true(all(_hi[w] <= inventory[w] for w in inventory),
            name="raising the economic limit never increases days of inventory",
            hint="A higher cutoff is reached sooner.")
expect_true(_hi["OD-003"] < inventory["OD-003"],
            name="OD-003's inventory shrinks at a higher economic limit (function uses econ)")

# ── (b) INDEPENDENT RECOMPUTE for one well at a fresh econ ──────────────
_r = KPIS.set_index("well").loc["OD-003"]
_d = _r.decline_30d_pct / 100.0
_expected = int(round(np.log(120.0 / _r.last_rate) / np.log(1 - _d) * 30))
expect(days_of_inventory(KPIS, econ=120.0)["OD-003"], _expected, tol={"abs": 0},
       name="days_of_inventory(econ=120) matches an independent from-scratch recompute")

# ── (c) FRESH FIELD: every well's inventory matches an independent recompute ──
# Element-wise, not just the argmin -- a constant dict keyed to OD-001..006 fails here.
_k2 = well_kpis(make_field(seed=202))
_inv2 = days_of_inventory(_k2, econ=75.0)
for _, _r2 in _k2.iterrows():
    _d2 = _r2.decline_30d_pct / 100.0
    if _d2 <= 0 or _r2.last_rate <= 75.0:
        _exp2 = 99999
    else:
        _exp2 = int(round(np.log(75.0 / _r2.last_rate) / np.log(1 - _d2) * 30))
    expect(_inv2[_r2.well], _exp2, tol={"abs": 0},
           name=f"fresh field: {_r2.well} days_of_inventory matches a from-scratch recompute")

# ── (d) SYNTHETIC kpis -- renamed wells, steepest decliner is NOT OD-003 ──
# Defeats both a hardcoded dict (wrong keys) and an OD-003-hardcoded closest_to_econ.
import pandas as pd
_syn = pd.DataFrame({
    "well": ["A", "B", "C", "D"],
    "last_rate": [500.0, 1200.0, 800.0, 300.0],
    "decline_30d_pct": [2.0, 18.0, 5.0, 1.0],          # B is the steepest decliner
    "uptime_pct": [99.0, 99.0, 99.0, 99.0],
    "cum_mbbl": [100.0, 200.0, 150.0, 50.0],
    "days_stale": [0, 0, 0, 0],
})
_inv_syn = days_of_inventory(_syn, econ=50.0)
expect_true(set(_inv_syn.keys()) == {"A", "B", "C", "D"},
            name="days_of_inventory keys come from the kpis passed in (renamed wells)",
            hint="A dict hardcoded to OD-001..OD-006 cannot answer for wells A-D.")
for _, _rs in _syn.iterrows():
    _ds = _rs.decline_30d_pct / 100.0
    _es = 99999 if (_ds <= 0 or _rs.last_rate <= 50.0) else int(round(np.log(50.0 / _rs.last_rate) / np.log(1 - _ds) * 30))
    expect(_inv_syn[_rs.well], _es, tol={"abs": 0},
           name=f"synthetic well {_rs.well}: days match an independent recompute")
expect_true(closest_to_econ(_syn) == "B",
            name="closest_to_econ is B (the steepest decliner here), not a hardcoded OD-003")

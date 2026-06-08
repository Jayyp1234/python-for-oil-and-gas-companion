import numpy as np

# ── build_dashboard exists and returns a dict with EXACTLY the 7 keys ────
expect_true(callable(build_dashboard), name="build_dashboard is a function")
expect_true(isinstance(dashboard, dict),
            name="dashboard is a dict",
            hint="build_dashboard must return a dict of scalar metrics.")
EXPECTED_KEYS = {
    "total_footage", "total_hours", "avg_rop", "avg_mse",
    "avg_efficiency_pct", "stick_slip_pct", "total_cost_usd",
}
expect_true(set(dashboard.keys()) == EXPECTED_KEYS,
            name="dashboard has exactly the 7 required keys",
            hint="Keys: total_footage, total_hours, avg_rop, avg_mse, "
                 "avg_efficiency_pct, stick_slip_pct, total_cost_usd.")

# ── Magnitude anchors on the seed-42 OML well (real numbers) ─────────────
expect(dashboard["avg_rop"], 55.18676, tol={"rel": 1e-3},
       name="avg ROP ~ 55.19 ft/hr on the seed-42 well",
       hint="avg_rop is just drilling_data['ROP (ft/hr)'].mean().")
expect(dashboard["avg_mse"], 56553.3396524, tol={"rel": 1e-3},
       name="avg MSE ~ 56,553 psi (Teale MSE with WOB in lbf)",
       hint="Pass WOB (klbf) * 1000 to compute_mse.")
expect(dashboard["total_footage"], 9193.8, tol={"abs": 1.0},
       name="total footage ~ 9193.8 ft (depth max - min)",
       hint="total_footage = Depth max - Depth min.")
expect(dashboard["total_hours"], 5000 * 2 / 60, tol={"abs": 1e-6},
       name="total hours = 5000 samples * (2/60) hr ~ 166.67 hr",
       hint="total_hours = len(df) * interval_hr.")

# ── Bounded / sign anchors ───────────────────────────────────────────────
expect_true(0.0 <= dashboard["avg_efficiency_pct"] <= 100.0,
            name="avg efficiency is a percentage in [0, 100]",
            hint="Clip ccs/mse*100 to [0, 100] before averaging.")
expect_true(0.0 <= dashboard["stick_slip_pct"] <= 100.0,
            name="stick-slip fraction is a percentage in [0, 100]",
            hint="stick_slip_pct = 100 * detect_stick_slip(...).mean().")
expect_true(dashboard["total_cost_usd"] > 0.0,
            name="total cost is positive")

# ── Internal consistency: cost is spread_rate * total_hours exactly ──────
expect(dashboard["total_cost_usd"], SPREAD_RATE_PER_HR * dashboard["total_hours"],
       tol={"rel": 1e-9},
       name="total_cost_usd == SPREAD_RATE_PER_HR * total_hours",
       hint="Cost is just the rig spread rate times hours on bottom.")

# ── The pulled-out scalars match the dict ────────────────────────────────
expect(total_footage, dashboard["total_footage"], tol={"abs": 1e-9},
       name="top-level total_footage matches dashboard['total_footage']")
expect(total_cost_usd, dashboard["total_cost_usd"], tol={"abs": 1e-6},
       name="top-level total_cost_usd matches dashboard['total_cost_usd']")

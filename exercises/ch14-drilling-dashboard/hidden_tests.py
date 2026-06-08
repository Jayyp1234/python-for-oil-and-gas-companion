import numpy as np
import pandas as pd


# ── (a) FRESH input the visible tests never used: a small synthetic well ──
# 120 rows so the rolling(window=50) stick-slip detector has valid output, with
# an injected torque oscillation at steady RPM (a real stick-slip signature).
# A hardcoded dict of the seed-42 numbers (footage 9193.8, mse 56553, ...)
# cannot match these.
np.random.seed(1414)
_m = 120
_depth = np.cumsum(np.abs(np.random.normal(20, 5, _m))) + 3000.0
_rop = np.clip(np.abs(np.random.normal(40, 12, _m)), 5, 200)
_wob = np.clip(np.abs(np.random.normal(28, 4, _m)), 5, 50)
_rpm = np.clip(np.abs(np.random.normal(120, 4, _m)), 40, 180).round().astype(int)
_torque = np.clip(np.abs(np.random.normal(8000, 600, _m)), 800, 30000)
_ss = np.zeros(_m)
_ss[60:110] = 4000 * np.sin(np.linspace(0, 40, 50))   # stick-slip oscillation
_torque = np.clip(_torque + _ss, 800, 30000).round().astype(int)

_fresh = pd.DataFrame({
    "Depth (ft)": np.round(_depth, 1),
    "ROP (ft/hr)": np.round(_rop, 1),
    "WOB (klbf)": np.round(_wob, 1),
    "RPM": _rpm,
    "Torque (ft-lbs)": _torque,
})

_d = build_dashboard(_fresh)

# Independent recompute of EVERY field WITHOUT build_dashboard, compute_mse,
# detect_stick_slip, or ccs_estimate -- a from-scratch second implementation.
_n = len(_fresh)
_ref_footage = float(_fresh["Depth (ft)"].max() - _fresh["Depth (ft)"].min())
_ref_hours = float(_n * TIME_INTERVAL_HR)
_ref_rop = float(_fresh["ROP (ft/hr)"].mean())

_tq = _fresh["Torque (ft-lbs)"].to_numpy(float)
_rp = _fresh["RPM"].to_numpy(float)
_wb = _fresh["WOB (klbf)"].to_numpy(float) * 1000.0   # klbf -> lbf
_ro = _fresh["ROP (ft/hr)"].to_numpy(float)
_db = BIT_DIAMETER
_ro_safe = np.where(_ro > 0, _ro, 1e-6)
# inline Teale MSE (independent of compute_mse)
_mse_inline = 480.0 * _tq * _rp / (_db * _db * _ro_safe) + 4.0 * _wb / (np.pi * _db * _db)
_ref_mse = float(_mse_inline.mean())

_ccs_inline = 5000.0 + 1.5 * _fresh["Depth (ft)"].to_numpy(float)
_eff_inline = np.clip(_ccs_inline / _mse_inline * 100.0, 0, 100)
_ref_eff = float(_eff_inline.mean())

# inline rolling-CV stick-slip recompute (independent of detect_stick_slip)
_W = 50
_tq_s = pd.Series(_tq)
_rp_s = pd.Series(_rp)
_tq_mean = _tq_s.rolling(_W).mean()
_tq_std = _tq_s.rolling(_W).std()
_rpm_std = _rp_s.rolling(_W).std()
_cv = _tq_std / _tq_mean.replace(0, np.nan)
_flag = (_cv > 0.3) & (_rpm_std < 15)
_ref_ss = float(100.0 * _flag.mean())

_ref_cost = float(SPREAD_RATE_PER_HR * _ref_hours)

expect(_d["total_footage"], _ref_footage, tol={"rel": 1e-6},
       name="fresh df: total_footage matches independent recompute")
expect(_d["total_hours"], _ref_hours, tol={"rel": 1e-6},
       name="fresh df: total_hours matches len(df)*interval_hr")
expect(_d["avg_rop"], _ref_rop, tol={"rel": 1e-6},
       name="fresh df: avg_rop matches independent mean")
expect(_d["avg_mse"], _ref_mse, tol={"rel": 1e-6},
       name="fresh df: avg_mse matches an independent inline Teale MSE")
expect(_d["avg_efficiency_pct"], _ref_eff, tol={"rel": 1e-6},
       name="fresh df: avg_efficiency_pct matches inline ccs/mse clip")
expect_true(_ref_ss > 0.0,
            name="fresh df: injected stick-slip is actually detectable")
expect(_d["stick_slip_pct"], _ref_ss, tol={"rel": 1e-3},
       name="fresh df: stick_slip_pct matches inline rolling-CV recompute")
expect(_d["total_cost_usd"], _ref_cost, tol={"rel": 1e-6},
       name="fresh df: total_cost_usd matches spread_rate*hours")


# ── (b) Internal-consistency relationships that hold for ANY df ───────────
expect(_d["total_cost_usd"], SPREAD_RATE_PER_HR * _d["total_hours"], tol={"rel": 1e-9},
       name="cost == spread_rate * total_hours (definition)")
expect(_d["total_hours"], len(_fresh) * TIME_INTERVAL_HR, tol={"rel": 1e-9},
       name="total_hours == len(df) * interval_hr (definition)")
expect_true(0.0 <= _d["avg_efficiency_pct"] <= 100.0,
            name="avg_efficiency_pct stays in [0, 100] on the fresh df")
expect_true(_d["avg_mse"] > 0.0,
            name="avg_mse is strictly positive")
expect_true(_d["total_footage"] > 0.0,
            name="total_footage is positive (depth increases down the well)")


# ── (c) Scaling: doubling the spread rate doubles cost, nothing else ─────
_d_base = build_dashboard(_fresh)
_d_2x = build_dashboard(_fresh, spread_rate=2 * SPREAD_RATE_PER_HR)
expect(_d_2x["total_cost_usd"], 2.0 * _d_base["total_cost_usd"], tol={"rel": 1e-9},
       name="doubling spread_rate doubles total_cost_usd",
       hint="Cost is linear in the spread rate.")
for _k in ("total_footage", "total_hours", "avg_rop", "avg_mse",
           "avg_efficiency_pct", "stick_slip_pct"):
    expect(_d_2x[_k], _d_base[_k], tol={"rel": 1e-9},
           name=f"doubling spread_rate leaves {_k} unchanged")

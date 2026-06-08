import numpy as np


# ── (a) Fresh window: a depth band that is NOT one of the three book runs ─
# Independently recompute EVERY field without calling analyze_bit_run.
# A solution that returns hardcoded run-0/1/2 numbers cannot pass this.
def _ref_run(df, lo, hi, bit_cost):
    sub = df[(df.Depth >= lo) & (df.Depth < hi)]
    footage = float(sub.Depth.max() - sub.Depth.min())
    hours = float(len(sub) * TIME_INTERVAL_HR)
    avg_rop = float(sub.ROP.mean())
    # MSE recomputed from scratch (not via compute_mse), straight from the eq:
    db = BIT_DIAMETER
    t = np.asarray(sub.Torque, dtype=float)
    r = np.asarray(sub.RPM, dtype=float)
    w = np.asarray(sub.WOB, dtype=float) * 1000.0
    rop = np.asarray(sub.ROP, dtype=float)
    rop_safe = np.where(rop > 0, rop, 1e-6)
    mse = 480 * t * r / (db**2 * rop_safe) + 4 * w / (np.pi * db**2)
    avg_mse = float(mse.mean())
    cost_per_foot = (bit_cost + SPREAD_RATE_PER_HR * hours) / footage
    return {
        "footage": footage, "hours": hours, "avg_rop": avg_rop,
        "avg_mse": avg_mse, "cost_per_foot": cost_per_foot,
    }


_got = analyze_bit_run(well, 2000, 5000, 15000)
_ref = _ref_run(well, 2000, 5000, 15000)
for _k in ("footage", "hours", "avg_rop", "avg_mse", "cost_per_foot"):
    expect(_got[_k], _ref[_k], tol={"rel": 1e-6},
           name=f"fresh window 2000-5000 ft @ $15k: '{_k}' matches scratch recompute",
           hint="Slice [lo, hi), then footage/hours/avg_rop/avg_mse/cost_per_foot.")

# A second fresh window for good measure.
_got2 = analyze_bit_run(well, 4500, 8000, 9000)
_ref2 = _ref_run(well, 4500, 8000, 9000)
for _k in ("footage", "hours", "avg_rop", "cost_per_foot"):
    expect(_got2[_k], _ref2[_k], tol={"rel": 1e-6},
           name=f"fresh window 4500-8000 ft @ $9k: '{_k}' matches scratch recompute")


# ── (b) Physical / algebraic relationships ───────────────────────────────
# hours is exactly proportional to the row count of the window.
_wa = analyze_bit_run(well, 1000, 4000, 10000)
_wb = analyze_bit_run(well, 1000, 7000, 10000)
_na = len(well[(well.Depth >= 1000) & (well.Depth < 4000)])
_nb = len(well[(well.Depth >= 1000) & (well.Depth < 7000)])
expect(_wb["hours"] / _wa["hours"], _nb / _na, tol={"rel": 1e-9},
       name="hours ratio equals row-count ratio (hours = n_rows * interval)",
       hint="hours must be len(sub) * interval_hr, nothing else.")

# Lower bit cost -> strictly lower cost per foot (same window, otherwise equal).
_full = analyze_bit_run(well, 2000, 5000, 30000)
_half = analyze_bit_run(well, 2000, 5000, 15000)
expect_true(_half["cost_per_foot"] < _full["cost_per_foot"],
            name="halving the bit invoice strictly lowers cost per foot",
            hint="cost_per_foot = (bit_cost + spread*hours) / footage.")

# Higher spread rate -> strictly higher cost per foot (everything else fixed).
_slow_rig = analyze_bit_run(well, 2000, 5000, 15000, spread_rate=SPREAD_RATE_PER_HR * 2)
expect_true(_slow_rig["cost_per_foot"] > _half["cost_per_foot"],
            name="doubling the rig spread rate raises cost per foot")

# The bit-cost term enters cost_per_foot linearly: closed-form delta check.
_w1 = analyze_bit_run(well, 3000, 6000, 0.0)
_w2 = analyze_bit_run(well, 3000, 6000, 50000.0)
expect(_w2["cost_per_foot"] - _w1["cost_per_foot"], 50000.0 / _w1["footage"],
       tol={"rel": 1e-6},
       name="cost_per_foot rises by bit_cost / footage (linear in invoice)")


# ── (c) best_bit recompute: independent argmin over the three runs ───────
_cpf_ref = []
for (_lo, _hi), _cost in zip(BIT_RUNS, BIT_COSTS):
    _cpf_ref.append(_ref_run(well, _lo, _hi, _cost)["cost_per_foot"])
expect(best_bit(well, BIT_RUNS, BIT_COSTS), int(np.argmin(_cpf_ref)),
       name="best_bit returns the independently computed argmin of cost/ft")
expect(best_idx, int(np.argmin(_cpf_ref)),
       name="best_idx matches the independent argmin of cost/ft")

# best_bit follows a re-priced scenario: make the LAST run dirt cheap & shallow.
# An always-return-0 stub cannot satisfy this.
_runs_alt = [(0, 3500), (3500, 7200), (7200, 7400)]
_costs_alt = [80000.0, 80000.0, 100.0]
_cpf_alt = [_ref_run(well, lo, hi, c)["cost_per_foot"]
            for (lo, hi), c in zip(_runs_alt, _costs_alt)]
expect(best_bit(well, _runs_alt, _costs_alt), int(np.argmin(_cpf_alt)),
       name="best_bit tracks a re-priced scenario (not hardcoded to 0)")

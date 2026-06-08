# ── Fresh log the visible tests never used ───────────────────────────────
# Two drilling lines (must be summed), a 'reaming' line that is NOT productive
# (so it must fall into NPT), and trip/waiting NPT lines. A solution that only
# special-cases the visible activity names, or returns a hardcoded 92/102/194,
# cannot pass this.
_fresh = [
    ('drilling', 50.0),
    ('trip',     10.0),
    ('drilling', 30.0),
    ('waiting',   5.0),
    ('reaming',   5.0),
]

# Independent recompute WITHOUT calling categorize_time.
_prod = 0.0
_total = 0.0
for _activity, _h in _fresh:
    _total += _h
    if _activity in PRODUCTIVE_ACTIVITIES:
        _prod += _h
_npt = _total - _prod                  # 50 + 30 productive = 80; trip+waiting+reaming = 20
_prod_pct = _prod / _total * 100       # 80 / 100 * 100 = 80.0
_npt_pct = _npt / _total * 100         # 20.0

_summary = categorize_time(_fresh)
expect(_summary['productive_hours'], _prod, tol={"abs": 1e-6},
       name="fresh log: productive hours match independent recompute (80)")
expect(_summary['npt_hours'], _npt, tol={"abs": 1e-6},
       name="fresh log: NPT hours match independent recompute (20)")
expect(_summary['total_hours'], _total, tol={"abs": 1e-6},
       name="fresh log: total hours match independent recompute (100)")
expect(_summary['productive_pct'], _prod_pct, tol={"abs": 1e-6},
       name="fresh log: productive % matches independent recompute (80%)")
expect(_summary['npt_pct'], _npt_pct, tol={"abs": 1e-6},
       name="fresh log: NPT % matches independent recompute (20%)")

# 'reaming' is unknown but NOT productive, so it must be counted as NPT, not
# dropped. Productive (80) + NPT (20) must still cover the full 100 hours.
expect(_summary['productive_hours'] + _summary['npt_hours'], _total, tol={"abs": 1e-6},
       name="fresh log: productive + NPT covers ALL hours (unknown 'reaming' is NPT)")

# ── Relationship: percentages always sum to 100 ──────────────────────────
expect(_summary['productive_pct'] + _summary['npt_pct'], 100.0, tol={"abs": 1e-6},
       name="fresh log: productive % + NPT % = 100")

# ── All-drilling log: zero NPT, 100% productive ──────────────────────────
_all_drill = [('drilling', 40.0), ('drilling', 60.0)]
_ad = categorize_time(_all_drill)
expect(_ad['npt_hours'], 0.0, tol={"abs": 1e-6},
       name="all-drilling log: NPT hours = 0")
expect(_ad['productive_pct'], 100.0, tol={"abs": 1e-6},
       name="all-drilling log: productive % = 100")

# ── No-drilling log: zero productive, 100% NPT ───────────────────────────
_no_drill = [('trip', 12.0), ('waiting', 8.0)]
_nd = categorize_time(_no_drill)
expect(_nd['productive_hours'], 0.0, tol={"abs": 1e-6},
       name="no-drilling log: productive hours = 0")
expect(_nd['npt_pct'], 100.0, tol={"abs": 1e-6},
       name="no-drilling log: NPT % = 100")

# ── Invisible lost time relationships ────────────────────────────────────
# Independent productive total for the fresh log = 80 hr.
_actual_fresh = sum(h for a, h in _fresh if a in PRODUCTIVE_ACTIVITIES)

# (1) best == actual  ->  ILT == 0 (no inefficiency vs benchmark).
expect(invisible_lost_time(_fresh, _actual_fresh), 0.0, tol={"abs": 1e-6},
       name="ILT = 0 when best-in-class equals actual drilling hours")

# (2) best < actual  ->  ILT > 0 and equals the exact difference.
_best = 60.0
expect(invisible_lost_time(_fresh, _best), _actual_fresh - _best, tol={"abs": 1e-6},
       name="ILT equals (actual productive - best) when best < actual")
expect_true(invisible_lost_time(_fresh, _best) > 0,
            name="ILT is positive when actual drilling exceeds best-in-class")

# (3) best > actual  ->  ILT < 0 (well outperformed the benchmark).
expect_true(invisible_lost_time(_fresh, 100.0) < 0,
            name="ILT is negative when the well beats the benchmark")

# (4) On the original log, ILT is exactly productive_hours - best (defeats a
#     hardcoded 22.0 that ignores its arguments).
_orig_prod = categorize_time(OPS_LOG)['productive_hours']
expect(invisible_lost_time(OPS_LOG, 80.0), _orig_prod - 80.0, tol={"abs": 1e-6},
       name="ILT tracks the best_drill_hours argument (not a fixed constant)")

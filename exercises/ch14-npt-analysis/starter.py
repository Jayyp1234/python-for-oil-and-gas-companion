# ── OML-58 operations log + benchmark (do not edit) ──────────────────────
# Rolled-up rig time by activity (hours). Drilling is the only PRODUCTIVE
# bucket; everything else (connections, trips, circulation, stuck pipe,
# waiting) is non-productive time (NPT).
OPS_LOG = [
    ('drilling',    92.0),
    ('connection',  14.0),
    ('trip',        22.0),
    ('circulation',  8.0),
    ('stuck_pipe',  48.0),
    ('waiting',     10.0),
]
PRODUCTIVE_ACTIVITIES = {'drilling'}     # the ONLY productive bucket
BEST_IN_CLASS_DRILL_HOURS = 70.0         # offset on-bottom hours for the same footage


def categorize_time(ops_log, productive=PRODUCTIVE_ACTIVITIES):
    """Split an operations log into productive vs non-productive time.

    Returns a dict with keys:
      'productive_hours', 'npt_hours', 'total_hours', 'productive_pct', 'npt_pct'
    Any activity NOT in `productive` is counted as NPT.
    """
    # TODO: productive_hours = sum of h for (activity, h) where activity in productive
    # TODO: total_hours = sum of all h in ops_log
    # TODO: npt_hours = total_hours - productive_hours
    # TODO: productive_pct = productive_hours / total_hours * 100
    # TODO: npt_pct = npt_hours / total_hours * 100
    # TODO: return {'productive_hours': ..., 'npt_hours': ..., 'total_hours': ...,
    # TODO:         'productive_pct': ..., 'npt_pct': ...}
    pass


def invisible_lost_time(ops_log, best_drill_hours, productive=PRODUCTIVE_ACTIVITIES):
    """Hours lost to slow drilling vs the best-in-class offset.

    = (actual productive hours) - best_drill_hours
    """
    # TODO: actual = sum of h for (activity, h) where activity in productive
    # TODO: return actual - best_drill_hours
    pass


# TODO: time_summary = categorize_time(OPS_LOG)
time_summary = None
# TODO: productive_pct = time_summary['productive_pct']
productive_pct = None
# TODO: npt_pct = time_summary['npt_pct']
npt_pct = None
# TODO: ilt_hours = invisible_lost_time(OPS_LOG, BEST_IN_CLASS_DRILL_HOURS)
ilt_hours = None

print("time summary:", time_summary)
print("productive %:", productive_pct, "  npt %:", npt_pct)
print("invisible lost time (hr):", ilt_hours)

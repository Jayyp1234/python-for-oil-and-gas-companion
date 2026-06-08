import numpy as np


# ── Verified OML-58 offset time-depth data (from chapter 14.8, do not edit) ──
# All four wells drilled the same hole section and share one depth grid (ft).
# Days are cumulative elapsed days to reach each depth. The CURRENT well is the
# chapter's Well A: a 2-day stuck-pipe event at 6,500 ft pushed it to 24 days.
CURRENT_DEPTHS = np.array([0, 500, 1500, 3000, 4500, 5500, 6500, 7500, 8500, 9200], float)
CURRENT_DAYS   = np.array([0, 0.5, 1.5, 3, 5.5, 8, 11, 16, 20, 24], float)
OFFSET_DEPTHS  = CURRENT_DEPTHS                       # offsets use the same depth grid
OFFSET_B_DAYS  = np.array([0, 0.5, 1.5, 3, 5, 7.5, 10, 13, 16.5, 20], float)
OFFSET_C_DAYS  = np.array([0, 0.6, 1.8, 3.5, 5.2, 7, 9.5, 12, 15, 18.5], float)
OFFSET_D_DAYS  = np.array([0, 0.55, 1.6, 3.2, 5.3, 7.8, 10.5, 13.5, 17, 21], float)

# Common comparison grid: 0 .. 9200 ft in 200-ft steps (47 nodes).
DEPTH_GRID = np.arange(0, 9201, 200.0)


def interp_days(depths, days, query_depths=DEPTH_GRID):
    """Resample one well's time-depth curve onto query_depths (np.interp wrapper)."""
    # TODO: return np.interp(query_depths, depths, days)
    pass


def composite_best(wells, query_depths=DEPTH_GRID):
    """Composite best curve: element-wise MINIMUM days across all wells.

    wells is a list of (depths, days) tuples. Interpolate every well onto
    query_depths and return the fastest (smallest) time at each depth.
    """
    # TODO: curves = [interp_days(d, t, query_depths) for (d, t) in wells]
    # TODO: return np.minimum.reduce(curves)
    pass


def time_savings(current, wells, query_depths=DEPTH_GRID):
    """Days saveable if the current well had matched the composite best.

    current is the (depths, days) tuple for the current well; wells is the list
    of all wells (including current). Returns current_total - composite_total.
    """
    # TODO: cur_d, cur_t = current
    # TODO: current_total = float(interp_days(cur_d, cur_t, query_depths)[-1])
    # TODO: composite_total = float(composite_best(wells, query_depths)[-1])
    # TODO: return current_total - composite_total
    pass


# Build the four-well list (current + B + C + D) and compute the outputs.
WELLS = [
    (CURRENT_DEPTHS, CURRENT_DAYS),
    (OFFSET_DEPTHS, OFFSET_B_DAYS),
    (OFFSET_DEPTHS, OFFSET_C_DAYS),
    (OFFSET_DEPTHS, OFFSET_D_DAYS),
]

# TODO: composite_curve = composite_best(WELLS)
# TODO: current_total = float(interp_days(CURRENT_DEPTHS, CURRENT_DAYS)[-1])
# TODO: composite_total = float(composite_curve[-1])
# TODO: savings_days = time_savings((CURRENT_DEPTHS, CURRENT_DAYS), WELLS)
composite_curve = None
current_total = None
composite_total = None
savings_days = None

print("current total days:   ", current_total)
print("composite total days: ", composite_total)
print("days saveable:        ", savings_days)

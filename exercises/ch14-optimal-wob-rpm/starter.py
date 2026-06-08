import numpy as np
import pandas as pd


# ── Verified constant-formation interval generator + bin edges (do not edit) ──
# A single OML-58 drilling interval: rock strength is fixed, so ROP responds only
# to WOB and RPM. ROP rises with both but rolls over at high values (a real
# interior sweet spot) plus N(0, 3) measurement noise. Seeded for reproducibility.
WOB_BINS = np.arange(10, 50, 5)    # edges 10, 15, 20, 25, 30, 35, 40, 45
RPM_BINS = np.arange(60, 200, 20)  # edges 60, 80, 100, 120, 140, 160, 180


def make_interval():
    """Build the constant-formation interval DataFrame (do not edit)."""
    np.random.seed(11)
    n = 2000
    WOB = np.random.uniform(10, 45, n)
    RPM = np.random.uniform(60, 180, n)
    ROP = (5 + 1.2 * WOB + 0.15 * RPM
           - 0.01 * (WOB - 35) ** 2 - 0.0008 * (RPM - 150) ** 2
           + np.random.normal(0, 3, n))
    return pd.DataFrame({"WOB": WOB, "RPM": RPM, "ROP": ROP})


interval = make_interval()


# ── Your work starts here ────────────────────────────────────────────────────
def rop_grid(df, wob_bins=WOB_BINS, rpm_bins=RPM_BINS):
    """Mean ROP per (WOB bin, RPM bin) cell as a 2-D table.

    Rows are WOB bins, columns are RPM bins, values are mean ROP.
    """
    # TODO: d = df.copy()
    # TODO: d["WOB_bin"] = pd.cut(d["WOB"], bins=wob_bins)
    # TODO: d["RPM_bin"] = pd.cut(d["RPM"], bins=rpm_bins)
    # TODO: group by both bins, take mean ROP, and unstack RPM into columns
    # TODO: return the resulting 2-D table
    pass


def optimal_wob_rpm(df, wob_bins=WOB_BINS, rpm_bins=RPM_BINS):
    """Return (best_wob, best_rpm, best_rop) for the highest-mean-ROP cell.

    best_wob, best_rpm are pandas Interval objects; best_rop is a float.
    """
    # TODO: grid = rop_grid(df, wob_bins, rpm_bins)
    # TODO: stack the grid to a Series indexed by (WOB bin, RPM bin)
    # TODO: best_wob, best_rpm = the idxmax() index pair
    # TODO: best_rop = float of the max
    # TODO: return best_wob, best_rpm, best_rop
    pass


# TODO: grid = rop_grid(interval)
# TODO: best_wob, best_rpm, best_rop = optimal_wob_rpm(interval)
grid = None
best_wob = None
best_rpm = None
best_rop = None

print("grid shape:", None if grid is None else grid.shape)
print("best WOB bin:", best_wob, "  best RPM bin:", best_rpm)
print("best mean ROP (ft/hr):", best_rop)

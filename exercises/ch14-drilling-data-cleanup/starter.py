import numpy as np
import pandas as pd


# ── verified raw drilling log (do not edit) ──────────────────────────────
# Deterministic OML-127 raw log: 240 rows = one active-drilling block plus
# KNOWN non-drilling rows. Active drilling (per the book) is the row mask
#   ROP (ft/hr) > 0  AND  WOB (klbf) > 5  AND  RPM > 30.
# Injected non-drilling rows each fail exactly one channel:
#   tripping    -> ROP = 0          (no rock cut)
#   circulating -> WOB = 2.0 (<=5)  (mud moving, bit off bottom)
#   connection  -> RPM = 0  (<=30)  (drillstring not turning)
def _build_raw_log():
    np.random.seed(140)
    n_total = 240
    n_active = 180  # rows 0..179 are the active-drilling block
    depth = 8000.0 + np.cumsum(np.full(n_total, 5.0))
    rop = np.zeros(n_total)
    wob = np.zeros(n_total)
    rpm = np.zeros(n_total)

    # Active-drilling block: every channel clears its threshold (ROP>0, WOB>5, RPM>30).
    rop[:n_active] = np.round(np.random.uniform(1.0, 120.0, n_active), 1)
    wob[:n_active] = np.round(np.random.uniform(12.0, 40.0, n_active), 1)
    rpm[:n_active] = np.round(np.random.uniform(60.0, 170.0, n_active)).astype(float)

    # Tripping rows (180..199): ROP = 0.
    s = slice(180, 200)
    rop[s] = 0.0
    wob[s] = np.round(np.random.uniform(8.0, 20.0, 20), 1)
    rpm[s] = np.round(np.random.uniform(40.0, 120.0, 20)).astype(float)

    # Circulating rows (200..219): WOB = 2.0 (<= 5).
    s = slice(200, 220)
    rop[s] = np.round(np.random.uniform(0.5, 5.0, 20), 1)
    wob[s] = 2.0
    rpm[s] = np.round(np.random.uniform(40.0, 120.0, 20)).astype(float)

    # Connection rows (220..239): RPM = 0 (<= 30).
    s = slice(220, 240)
    rop[s] = np.round(np.random.uniform(0.5, 5.0, 20), 1)
    wob[s] = np.round(np.random.uniform(8.0, 20.0, 20), 1)
    rpm[s] = 0.0

    return pd.DataFrame({
        "Depth (ft)": np.round(depth, 1),
        "ROP (ft/hr)": rop,
        "WOB (klbf)": wob,
        "RPM": rpm.astype(int),
    })


raw_log = _build_raw_log()


def filter_active_drilling(df, rop_min=0.0, wob_min=5.0, rpm_min=30.0):
    """Return only the active-drilling rows of a drilling log.

    A row is active drilling when (book thresholds, all STRICT >):
        ROP (ft/hr) > rop_min  AND  WOB (klbf) > wob_min  AND  RPM > rpm_min
    """
    # TODO: mask = (df["ROP (ft/hr)"] > rop_min) & (df["WOB (klbf)"] > wob_min) & (df["RPM"] > rpm_min)
    # TODO: return df[mask]
    pass


def active_fraction(df, **kw):
    """Return the active-drilling percentage (0-100) of a log."""
    # TODO: return 100.0 * len(filter_active_drilling(df, **kw)) / len(df)
    pass


# TODO: active_df = filter_active_drilling(raw_log)
# TODO: n_active = int(len(active_df))
# TODO: n_total = int(len(raw_log))
# TODO: active_pct = active_fraction(raw_log)
active_df = None
n_active = None
n_total = None
active_pct = None

print("total rows:", n_total, " active rows:", n_active)
print("active drilling fraction (%):", active_pct)

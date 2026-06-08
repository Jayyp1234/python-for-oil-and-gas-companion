import numpy as np
import pandas as pd


# ── Verified chapter surveillance series builder (do not edit) ───────────
# Reproduces the seed-42 synthetic well from the chapter ch13-surveillance
# cell: gentle Arps-style decline + Gaussian noise, with an injected fault
# (sudden ~60% drop at day 200, partial recovery, new lower baseline).
DAYS = 365


def build_series():
    np.random.seed(42)
    base_rate = 1200 * np.exp(-0.0005 * np.arange(DAYS))
    noise = np.random.normal(0, 30, DAYS)
    normal = base_rate + noise
    anomaly = normal.copy()
    anomaly[200:230] *= 0.4   # sudden 60% drop
    anomaly[230:260] *= 0.7   # partial recovery
    anomaly[260:]    *= 0.85  # new lower baseline
    return np.round(anomaly, 0)


SERIES = build_series()              # length-365 oil-rate array (STB/d)
TRUE_ANOMALY_START = 200             # the injected drop begins at this index
WINDOWS = [7, 14, 30, 60]           # rolling-window sizes to sweep (days)
SIGMAS = [1.5, 2.0, 2.5, 3.0]      # sigma thresholds to sweep


def count_flags(series, window, sigma):
    """Rolling-mean +/- sigma*rolling-std anomaly count.

    Flag a point when rate < mean - sigma*std OR rate > mean + sigma*std.
    The NaN warm-up region (first window-1 points) is NOT flagged.
    Return the flag count as a plain int.
    """
    s = pd.Series(series)
    mean = s.rolling(window).mean()
    std = s.rolling(window).std()
    flags = (s < mean - sigma * std) | (s > mean + sigma * std)
    return int(flags.sum())


def tp_fp(series, window, sigma, true_start):
    """Return (true_positives, false_positives) as two ints.

    tp = flags at index >= true_start (inside the injected fault region)
    fp = flags at index <  true_start (noise upstream of the fault)
    """
    s = pd.Series(series)
    mean = s.rolling(window).mean()
    std = s.rolling(window).std()
    flags = (s < mean - sigma * std) | (s > mean + sigma * std)
    idx = np.where(flags.values)[0]
    tp = int(np.sum(idx >= true_start))
    fp = int(np.sum(idx < true_start))
    return tp, fp


flags_14_2 = count_flags(SERIES, 14, 2.0)
flags_7_2 = count_flags(SERIES, 7, 2.0)
tp_14_2, fp_14_2 = tp_fp(SERIES, 14, 2.0, TRUE_ANOMALY_START)

print("flags (14-day, 2.0-sigma):", flags_14_2)
print("flags (7-day,  2.0-sigma):", flags_7_2)
print("true positives / false positives (14, 2.0):", tp_14_2, "/", fp_14_2)

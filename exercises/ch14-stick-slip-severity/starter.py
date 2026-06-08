import numpy as np
import pandas as pd


# ── Verified stick-slip detector from the chapter (do not edit) ──────────
def detect_stick_slip(torque, rpm, window=50, torque_cv_threshold=0.3):
    """
    Detect stick-slip vibration from surface measurements.

    Stick-slip is indicated by high coefficient of variation
    in torque at relatively stable surface RPM.

    Parameters
    ----------
    torque : array-like
        Torque measurements (ft-lbs).
    rpm : array-like
        Surface RPM measurements.
    window : int
        Rolling window size.
    torque_cv_threshold : float
        Coefficient of variation threshold for flagging.

    Returns
    -------
    pandas.Series
        Boolean mask where True indicates stick-slip.
    """
    tq = pd.Series(torque)
    r = pd.Series(rpm)

    tq_mean = tq.rolling(window).mean()
    tq_std = tq.rolling(window).std()
    rpm_std = r.rolling(window).std()

    # Coefficient of variation in torque
    tq_cv = tq_std / tq_mean.replace(0, np.nan)

    # RPM should be relatively stable (driller holding steady)
    rpm_stable = rpm_std < 15

    return (tq_cv > torque_cv_threshold) & rpm_stable


# ── Self-contained OML well section (do not edit) ────────────────────────
def build_well():
    """600-row well with a clear injected stick-slip zone (8400-8800 ft)."""
    np.random.seed(99)
    n = 600
    depth = np.linspace(8000, 9200, n)
    torque = 6000 + np.random.normal(0, 150, n)
    rop = 40 + np.random.normal(0, 3, n)
    rpm = 120 + np.random.normal(0, 5, n)

    ss = (depth >= 8400) & (depth <= 8800)        # the stick-slip zone
    torque[ss] = 6000 + 4000 * np.sin(np.linspace(0, 80, ss.sum()))
    rop[ss] = rop[ss] - 18                          # ROP depressed by dysfunction

    return pd.DataFrame({"Depth": depth, "Torque": torque, "ROP": rop, "RPM": rpm})


well = build_well()


def stick_slip_severity(torque, window=30):
    """Rolling torque coefficient of variation, clipped to [0, 1].

    severity = rolling_std(ddof=1) / rolling_mean   (mean 0 -> NaN), clip [0, 1]
    Returns a pandas.Series the same length as torque (leading rows are NaN).
    """
    # TODO: tq = pd.Series(torque)
    # TODO: cv = tq.rolling(window).std() / tq.rolling(window).mean().replace(0, np.nan)
    # TODO: return cv.clip(0, 1)
    pass


def rop_reduction(df, severity_threshold=0.2, window=30):
    """Split rows by severity and quantify the ROP penalty.

    Returns {'rop_severe', 'rop_mild', 'reduction_pct'} where
      severe        = severity > severity_threshold
      mild          = severity <= severity_threshold
      reduction_pct = 100 * (1 - rop_severe / rop_mild)
    """
    # TODO: sev = stick_slip_severity(df["Torque"], window=window)
    # TODO: severe = sev > severity_threshold
    # TODO: mild = sev <= severity_threshold
    # TODO: rop_severe = df["ROP"][severe].mean()
    # TODO: rop_mild = df["ROP"][mild].mean()
    # TODO: reduction_pct = 100 * (1 - rop_severe / rop_mild)
    # TODO: return {"rop_severe": rop_severe, "rop_mild": rop_mild,
    # TODO:         "reduction_pct": reduction_pct}
    pass


# TODO: severity = stick_slip_severity(well["Torque"])
# TODO: max_severity = float(severity.max())
# TODO: reduction = rop_reduction(well)
# TODO: reduction_pct = float(reduction["reduction_pct"])
severity = None
max_severity = None
reduction = None
reduction_pct = None

print("max severity:", max_severity)
print("ROP loss in severe stick-slip (%):", reduction_pct)

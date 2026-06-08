import numpy as np
import matplotlib.pyplot as plt


# ── Arps exponential decline (do not edit) ───────────────────────────────
def arps_exponential(t, qi, Di):
    return qi * np.exp(-Di * t)


# Rates are bopd (bbl/DAY); t and Di are per-MONTH. The monthly trapezoid of
# q gives bopd·months, so multiply by days/month to report a VOLUME in bbl.
DAYS_PER_MONTH = 30.44

# ── OML 58 well OD-014: clean monthly rates, untrustworthy dates ─────────
qi_bopd = 1500.0
di_per_month = 0.10
t_months = np.arange(36)
q_bopd = arps_exponential(t_months, qi_bopd, di_per_month)


def cumulative_production(t_months, q_bopd):
    """Running cumulative produced (bbl) at each sample, monthly trapezoidal.

    First point is 0.0; each later point adds the trapezoid between
    consecutive rates. The trapezoid of a bopd rate over monthly steps is
    bopd·months, so multiply by DAYS_PER_MONTH to report barrels.
    """
    q = np.asarray(q_bopd, dtype=float)
    cum_bopd_months = np.concatenate([[0.0], np.cumsum((q[:-1] + q[1:]) / 2.0)])
    return cum_bopd_months * DAYS_PER_MONTH


def rate_cum_fit(t_months, q_bopd):
    """(slope, x_intercept_bbl) from a straight-line fit of q vs Np.

    The slope is a per-month rate (-Di) and is unit-agnostic, so fit q against
    the raw bopd·months cumulative. The x-intercept is a VOLUME (EUR to q = 0),
    so report it in barrels via DAYS_PER_MONTH.
    """
    q = np.asarray(q_bopd, dtype=float)
    cum_bopd_months = np.concatenate([[0.0], np.cumsum((q[:-1] + q[1:]) / 2.0)])
    slope, intercept = np.polyfit(cum_bopd_months, q, 1)
    x_intercept = -intercept / slope  # bopd·months, where the line hits q = 0
    x_intercept_bbl = x_intercept * DAYS_PER_MONTH
    return (float(slope), float(x_intercept_bbl))


def plot_rate_cum(t_months, q_bopd):
    """Figure of q (y) vs Np (x): scatter the data + draw the fitted line."""
    q = np.asarray(q_bopd, dtype=float)
    np_bbl = cumulative_production(t_months, q)
    slope_bbl, intercept = np.polyfit(np_bbl, q, 1)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(np_bbl, q, s=24, label="OD-014 data")
    ax.plot(np_bbl, slope_bbl * np_bbl + intercept, color="crimson",
            label=f"fit: q = {intercept:.0f} {slope_bbl:+.5f}·Np")
    ax.set_xlabel("Cumulative production Np (bbl)")
    ax.set_ylabel("Oil rate q (bopd)")
    ax.set_title("OD-014 rate-cumulative (q vs Np) - exponential decline")
    ax.legend()
    ax.grid(True, alpha=0.3)
    return fig


np_bbl = cumulative_production(t_months, q_bopd)
slope, x_intercept_bbl = rate_cum_fit(t_months, q_bopd)
fig = plot_rate_cum(t_months, q_bopd)

print("Np final (bbl):", float(np_bbl[-1]))
print("slope (~ -Di):", slope)
print("x-intercept (~ qi/Di) bbl:", x_intercept_bbl)

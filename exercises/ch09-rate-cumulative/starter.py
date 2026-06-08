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
    # TODO: q = np.asarray(q_bopd, dtype=float)
    # TODO: cum = np.concatenate([[0.0], np.cumsum((q[:-1] + q[1:]) / 2.0)])
    # TODO: return cum * DAYS_PER_MONTH   # bopd·months -> bbl
    pass


def rate_cum_fit(t_months, q_bopd):
    """(slope, x_intercept_bbl) from a straight-line fit of q vs Np.

    The slope is a per-month rate (-Di) and is unit-agnostic; the x-intercept
    is a VOLUME (EUR to q = 0), so report it in barrels via DAYS_PER_MONTH.
    """
    # TODO: q = np.asarray(q_bopd, float)
    # TODO: cum = np.concatenate([[0.0], np.cumsum((q[:-1] + q[1:]) / 2.0)])  # bopd·months
    # TODO: slope, intercept = np.polyfit(cum, q, 1)        # slope is -Di (NOT scaled)
    # TODO: x_intercept_bbl = (-intercept / slope) * DAYS_PER_MONTH  # bbl at q = 0
    # TODO: return (float(slope), float(x_intercept_bbl))
    pass


def plot_rate_cum(t_months, q_bopd):
    """Figure of q (y) vs Np (x): scatter the data + draw the fitted line."""
    # TODO: np_bbl = cumulative_production(t_months, q_bopd)  # bbl
    # TODO: slope_bbl, intercept = np.polyfit(np_bbl, np.asarray(q_bopd, float), 1)
    # TODO: fig, ax = plt.subplots()
    # TODO: ax.scatter(np_bbl, q_bopd, label="OD-014 data")
    # TODO: ax.plot(np_bbl, slope_bbl * np_bbl + intercept, ...) # fitted straight line
    # TODO: ax.set_xlabel("Cumulative production Np (bbl)")
    # TODO: ax.set_ylabel("Oil rate q (bopd)")
    # TODO: return fig
    pass


# TODO: run the three functions on OD-014 and store the results.
np_bbl = None                      # cumulative_production(t_months, q_bopd)
slope = None                       # from rate_cum_fit
x_intercept_bbl = None             # from rate_cum_fit
fig = None                         # plot_rate_cum(t_months, q_bopd)

print("Np final (bbl):", None if np_bbl is None else float(np_bbl[-1]))
print("slope (~ -Di):", slope)
print("x-intercept (~ qi/Di) bbl:", x_intercept_bbl)

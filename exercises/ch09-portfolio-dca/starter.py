import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit


# ── Embedded Arps decline functions (do not edit) ────────────────────────
def arps_hyperbolic(t, qi, Di, b):
    return qi / (1.0 + b * Di * t) ** (1.0 / b)


def eur_hyperbolic(qi, Di, b, q_abandon):
    if qi <= q_abandon or b >= 1:
        return float("nan")
    return (qi ** b / (Di * (1.0 - b))) * (qi ** (1.0 - b) - q_abandon ** (1.0 - b))


# ── OML 58 portfolio: 20 deterministic noise-free hyperbolic wells ───────
# Well i (i = 0..19): qi = 1000+50i, Di = 0.08+0.004i, b = min(0.4+0.02i, 0.95).
def _build_wells():
    t_months = np.arange(36, dtype=float)
    wells = []
    for i in range(20):
        qi_bopd = 1000.0 + 50.0 * i
        di_per_month = 0.08 + 0.004 * i
        b_factor = min(0.4 + 0.02 * i, 0.95)
        q_bopd = arps_hyperbolic(t_months, qi_bopd, di_per_month, b_factor)
        wells.append({
            "name": f"OD-{i + 1:03d}",
            "t_months": t_months,
            "q_bopd": q_bopd,
        })
    return wells


WELLS = _build_wells()
Q_ABANDON_BOPD = 20.0
# q is in bbl/DAY but t and Di are per-MONTH, so eur_hyperbolic returns
# bopd*months - multiply by days/month to report a true barrel volume.
DAYS_PER_MONTH = 30.44


def auto_dca(t_months, q_bopd, q_abandon_bopd=Q_ABANDON_BOPD):
    """Fit hyperbolic Arps to one well, return {qi_bopd, di_per_month, b_factor, eur_bbl}."""
    # TODO: curve_fit arps_hyperbolic to (t_months, q_bopd)
    #       p0 = [q_bopd[0], 0.1, 0.5]; bounds keep Di>0 and 0<b<1.
    # TODO: unpack fitted qi, Di, b
    # TODO: eur_bbl = eur_hyperbolic(qi, Di, b, q_abandon_bopd) * DAYS_PER_MONTH
    #       (eur_hyperbolic returns bopd*months; * DAYS_PER_MONTH -> barrels)
    # TODO: return the four-key dict
    pass


def portfolio(wells):
    """Run auto_dca on every well; return {summary, total_eur_bbl, ranking}."""
    # TODO: summary = [auto_dca(...) + {"name": ...} for each well] (input order)
    # TODO: total_eur_bbl = sum of every well's eur_bbl
    # TODO: ranking = summary sorted by eur_bbl descending
    pass


result = None  # TODO: portfolio(WELLS)

# TODO: fig, axes = plt.subplots(1, 2, figsize=(14, 5))
#       axes[0] -> bar chart of eur_bbl per well
#       axes[1] -> histogram of fitted b_factor
#       label both axes on both panels; plt.show()

print("wells:", len(WELLS))
print("portfolio total EUR (bbl):",
      None if result is None else result["total_eur_bbl"])
print("top well:",
      None if result is None else result["ranking"][0]["name"])

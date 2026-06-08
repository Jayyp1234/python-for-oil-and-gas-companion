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
    t = np.asarray(t_months, dtype=float)
    q = np.asarray(q_bopd, dtype=float)
    p0 = [float(q[0]), 0.1, 0.5]
    bounds = ([1e-6, 1e-6, 1e-6], [np.inf, 5.0, 0.999])
    popt, _ = curve_fit(arps_hyperbolic, t, q, p0=p0, bounds=bounds, maxfev=100000)
    qi_bopd = float(popt[0])
    di_per_month = float(popt[1])
    b_factor = float(popt[2])
    # eur_hyperbolic returns bopd*months; * DAYS_PER_MONTH -> barrels.
    eur_bbl = float(eur_hyperbolic(qi_bopd, di_per_month, b_factor, q_abandon_bopd)
                    * DAYS_PER_MONTH)
    return {
        "qi_bopd": qi_bopd,
        "di_per_month": di_per_month,
        "b_factor": b_factor,
        "eur_bbl": eur_bbl,
    }


def portfolio(wells):
    """Run auto_dca on every well; return {summary, total_eur_bbl, ranking}."""
    summary = []
    for w in wells:
        fit = auto_dca(w["t_months"], w["q_bopd"])
        fit = dict(fit)
        fit["name"] = w["name"]
        summary.append(fit)
    total_eur_bbl = float(sum(row["eur_bbl"] for row in summary))
    ranking = sorted(summary, key=lambda row: row["eur_bbl"], reverse=True)
    return {
        "summary": summary,
        "total_eur_bbl": total_eur_bbl,
        "ranking": ranking,
    }


result = portfolio(WELLS)

# ── Portfolio plots: EUR bar chart + b-factor histogram ──────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

names = [row["name"] for row in result["summary"]]
eurs = [row["eur_bbl"] for row in result["summary"]]
axes[0].bar(range(len(names)), eurs)
axes[0].set_xlabel("Well")
axes[0].set_ylabel("EUR (bbl)")
axes[0].set_title("EUR by well - OML 58 portfolio")

b_factors = [row["b_factor"] for row in result["summary"]]
axes[1].hist(b_factors, bins=8)
axes[1].set_xlabel("Arps b-factor")
axes[1].set_ylabel("Well count")
axes[1].set_title("b-factor distribution")

fig.suptitle("OML 58 portfolio decline analysis", fontweight="bold")
plt.tight_layout()
plt.show()

print("wells:", len(WELLS))
print("portfolio total EUR (bbl):", result["total_eur_bbl"])
print("top well:", result["ranking"][0]["name"])

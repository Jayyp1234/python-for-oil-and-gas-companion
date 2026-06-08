import numpy as np


# ── Embedded Arps + modified-hyperbolic functions (do not edit) ──────────
def arps_hyperbolic(t, qi, Di, b):
    return qi / (1.0 + b * Di * t) ** (1.0 / b)


def eur_hyperbolic(qi, Di, b, q_abandon):
    if qi <= q_abandon or b >= 1:
        return float("nan")
    return (qi ** b / (Di * (1.0 - b))) * (qi ** (1.0 - b) - q_abandon ** (1.0 - b))


def modified_hyperbolic(t, qi, Di, b, Dmin):
    t = np.asarray(t, dtype=float)
    q = np.zeros_like(t)
    for i, ti in enumerate(t):
        D_t = Di / (1.0 + b * Di * ti)
        if D_t > Dmin:
            q[i] = qi / (1.0 + b * Di * ti) ** (1.0 / b)
        else:
            t_switch = (Di / Dmin - 1.0) / (b * Di)
            q_switch = qi / (1.0 + b * Di * t_switch) ** (1.0 / b)
            q[i] = q_switch * np.exp(-Dmin * (ti - t_switch))
    return q


# ── OD-014 shale well: standard hyperbolic fit returned b = 1.4 (b > 1!) ─
QI_BOPD = 3000.0  # qi is in bbl/DAY (bopd); t and Di are per-MONTH
DI_PER_MONTH = 0.30
B_FACTOR = 1.4
DMIN_LIST = [0.003, 0.005, 0.01]  # 0.3% / 0.5% / 1.0% per month
DAYS_PER_MONTH = 30.44  # bopd * months -> bbl


def eur_modified(qi, Di, b, Dmin, q_abandon=10.0, t_max=3000):
    """EUR (bbl) by numerically integrating modified_hyperbolic over months.

    qi is in bopd and t/Di are per month, so trapz gives bopd*months; multiply
    by DAYS_PER_MONTH to report barrels. t_max is large enough that the integral
    is abandonment-limited (q drops below q_abandon) for every Dmin, not cut off
    by the window.
    """
    # TODO: t = np.linspace(0, t_max, N) with a few thousand points
    # TODO: q = modified_hyperbolic(t, qi, Di, b, Dmin)
    # TODO: mask = q >= q_abandon  -> keep only producing points
    # TODO: return float(np.trapz(q[mask], t[mask]) * DAYS_PER_MONTH)
    pass


def compare_dmin(qi, Di, b, dmin_list):
    """Dict mapping each Dmin -> its modified-hyperbolic EUR (bbl)."""
    # TODO: return {dmin: eur_modified(qi, Di, b, dmin) for dmin in dmin_list}
    pass


eur_by_dmin = None  # TODO: compare_dmin(QI_BOPD, DI_PER_MONTH, B_FACTOR, DMIN_LIST)

print("standard hyperbolic EUR (b=1.4):", eur_hyperbolic(QI_BOPD, DI_PER_MONTH, B_FACTOR, 10.0))
print("modified EUR by Dmin:", eur_by_dmin)

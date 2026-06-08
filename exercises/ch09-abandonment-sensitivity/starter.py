import numpy as np


# ── Embedded Arps EUR closed form (do not edit) ──────────────────────────
def eur_hyperbolic(qi, Di, b, q_abandon):
    if qi <= q_abandon or b >= 1:
        return float("nan")
    return (qi ** b / (Di * (1.0 - b))) * (qi ** (1.0 - b) - q_abandon ** (1.0 - b))


# ── OD-014 hyperbolic fit (OML 58) + abandonment-rate schedule (bopd) ─────
# qi is bopd (bbl/DAY), Di and t are per-MONTH, so eur_hyperbolic returns
# bopd*months. Multiply by DAYS_PER_MONTH to report the EUR in barrels.
DAYS_PER_MONTH = 30.44
QI_BOPD = 1800.0
DI_PER_MONTH = 0.15
B_FACTOR = 0.6
Q_AB_LIST = [5.0, 10.0, 20.0, 50.0, 100.0]


def eur_vs_abandonment(qi_bopd, di_per_month, b_factor, q_ab_list):
    """Map each abandonment rate (bopd) -> hyperbolic EUR (bbl)."""
    # TODO: for each q_abandon_bopd in q_ab_list, compute the Arps result
    #   (bopd*months) and convert it to barrels with DAYS_PER_MONTH:
    #   eur_bbl = eur_hyperbolic(qi_bopd, di_per_month, b_factor, q_abandon_bopd) * DAYS_PER_MONTH
    # TODO: return a dict keyed by q_abandon_bopd -> eur_bbl
    pass


eur_table = None  # TODO: eur_vs_abandonment(QI_BOPD, DI_PER_MONTH, B_FACTOR, Q_AB_LIST)

print("EUR table:", eur_table)
if eur_table is not None:
    for q_ab in Q_AB_LIST:
        print(f"  q_abandon={q_ab:6.1f} bopd -> EUR={eur_table[q_ab]:,.0f} bbl")

import numpy as np


# ── Embedded Arps EUR function (do not edit) ─────────────────────────────
def eur_hyperbolic(qi, Di, b, q_abandon):
    if qi <= q_abandon or b >= 1:
        return float("nan")
    return (qi ** b / (Di * (1.0 - b))) * (qi ** (1.0 - b) - q_abandon ** (1.0 - b))


# ── OD-014 (OML 58): 200 deterministic EUR realizations ──────────────────
# We sweep the three uncertain Arps inputs across plausible ranges on a grid
# (5 qi x 5 Di x 8 b = 200 combos) and compute a hyperbolic EUR for each.
# Each realization is one equally-likely outcome for the well's reserves.
Q_ABANDON_BOPD = 20.0


def _build_eur_samples():
    qi_grid = np.linspace(1500.0, 2100.0, 5)      # initial rate (bopd)
    di_grid = np.linspace(0.09, 0.15, 5)          # initial decline (per month)
    b_grid = np.linspace(0.30, 0.90, 8)           # Arps b-factor
    samples = []
    for qi_bopd in qi_grid:
        for di_per_month in di_grid:
            for b_factor in b_grid:
                eur_bbl = eur_hyperbolic(qi_bopd, di_per_month, b_factor,
                                         Q_ABANDON_BOPD)
                samples.append(float(eur_bbl))
    return np.array(samples, dtype=float)


EUR_SAMPLES = _build_eur_samples()


def p_values(eur_samples):
    """Return {p90, p50, p10} EUR using the exceedance convention.

    p90 = 10th percentile (conservative), p50 = median,
    p10 = 90th percentile (optimistic). Each a plain float.
    """
    # TODO: p90 = float(np.percentile(eur_samples, 10))
    # TODO: p50 = float(np.percentile(eur_samples, 50))
    # TODO: p10 = float(np.percentile(eur_samples, 90))
    # TODO: return {"p90": p90, "p50": p50, "p10": p10}
    pass


result = None  # TODO: p_values(EUR_SAMPLES)

print("n samples:", len(EUR_SAMPLES))
print("result:", result)

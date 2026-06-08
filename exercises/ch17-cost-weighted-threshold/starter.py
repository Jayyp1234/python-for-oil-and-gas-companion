import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier


# ── Verified facies generator + constants (do not edit) ──────────────────
FACIES = {0: "Shale", 1: "Brine Sand", 2: "Gas Sand", 3: "Siltstone"}

# Each facies' centre in log space (GR, RHOB, NPHI, ln RT) and its scatter (the *_sd
# terms). Resistivity is centred on a LOG scale because it ranges over decades. Defined
# once and shared by the training-set and new-well generators below, which guarantees the
# rock physics is identical in training and inference.
CENTROIDS = {0: (108, 2.51, 0.33, np.log(3.5),  16, 0.080, 0.045, 0.40),
             1: (46,  2.28, 0.27, np.log(9.0),   18, 0.075, 0.045, 0.45),
             2: (43,  2.21, 0.21, np.log(15.0),  18, 0.085, 0.050, 0.55),
             3: (74,  2.40, 0.29, np.log(7.0),   21, 0.090, 0.050, 0.48)}

def make_facies_dataset(n=1500, seed=11):
    """Self-contained labelled facies set for OML 58: four logs -> rock type.

    Each facies has a centroid in log space (GR, RHOB, NPHI, log-RT) and realistic
    scatter. The gas sand deliberately overlaps the brine sandstone - same low GR
    and high porosity - separated only by its lower density and neutron and higher
    resistivity. That overlap, plus its rarity (7% of the section), is what makes it
    the hard class, exactly as in the field.
    """
    rng = np.random.default_rng(seed)
    facies = rng.choice([0, 1, 2, 3], size=n, p=[0.42, 0.33, 0.07, 0.18])  # imbalanced
    GR = np.zeros(n); RHOB = np.zeros(n); NPHI = np.zeros(n); RT = np.zeros(n)
    for f, (gr, rhob, nphi, lnrt, grs, rhs, nps, rts) in CENTROIDS.items():
        m = facies == f; k = int(m.sum())
        GR[m]   = gr + rng.normal(0, grs, k)
        RHOB[m] = rhob + rng.normal(0, rhs, k)
        NPHI[m] = np.clip(nphi + rng.normal(0, nps, k), 0, 0.55)
        RT[m]   = np.clip(np.exp(lnrt + rng.normal(0, rts, k)), 0.3, 600)
    return pd.DataFrame({"GR": np.round(GR, 1), "RHOB": np.round(RHOB, 3),
                         "NPHI": np.round(NPHI, 3), "RT": np.round(RT, 2),
                         "facies": facies})


# ── Cost constants + trained forest (do not edit) ────────────────────────
COST_MISS = 2_000_000        # dollars per missed gas foot (bypassed pay)
COST_FALSE_ALARM = 50_000    # dollars per false gas call (one more confirmation log)
GAS = 2                      # gas-sand class index

rock = make_facies_dataset()
X = rock[["GR", "RHOB", "NPHI", "RT"]].values
y = rock["facies"].values
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=0, stratify=y)
# n_estimators=200 keeps the grader under its time budget; forest is deterministic.
forest = RandomForestClassifier(n_estimators=200, random_state=0).fit(X_train, y_train)


def cost(threshold, gas_proba, is_gas):
    """Dollar cost of calling gas at `threshold`.

    Flag every foot with gas_proba >= threshold, then charge:
      COST_MISS        per true-gas foot NOT flagged (missed pay), and
      COST_FALSE_ALARM per flagged foot that is NOT gas (false alarm).
    Returns the total as a float.
    """
    # TODO: flagged = gas_proba >= threshold
    # TODO: missed_gas = int(np.sum(is_gas & ~flagged))
    # TODO: false_alarms = int(np.sum(flagged & ~is_gas))
    # TODO: return float(COST_MISS * missed_gas + COST_FALSE_ALARM * false_alarms)
    pass


def best_threshold(gas_proba, is_gas, grid=None):
    """Cost-minimising threshold over a grid.

    Returns (best_t, best_cost) for the t that MINIMISES cost(t, ...).
    On ties pick the lowest t (np.argmin returns the first minimum).
    """
    if grid is None:
        grid = np.round(np.arange(0.02, 0.601, 0.01), 2)
    # TODO: costs = np.array([cost(t, gas_proba, is_gas) for t in grid])
    # TODO: i = int(np.argmin(costs))
    # TODO: return float(grid[i]), float(costs[i])
    pass


gas_proba = forest.predict_proba(X_test)[:, 2]   # P(Gas Sand) for every test foot
is_gas = (y_test == GAS)

# TODO: best_t, best_cost = best_threshold(gas_proba, is_gas)
# TODO: cost_at_half = cost(0.5, gas_proba, is_gas)
best_t = None
best_cost = None
cost_at_half = None

print("cost at default 0.5 ($):", cost_at_half)
print("best threshold:", best_t, "  best cost ($):", best_cost)

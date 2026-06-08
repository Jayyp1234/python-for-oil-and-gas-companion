import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import recall_score


# ── Verified facies generator with a 5th class, Coal (do not edit) ───────
# Facies 0-3 are copied VERBATIM from chapter 17; Coal is the new fifth class:
# very low density (~1.5 g/cc), low gamma ray, high resistivity -- a distinct,
# unmistakable log signature, unlike the gas sand that overlaps the brine sand.
FACIES = {0: "Shale", 1: "Brine Sand", 2: "Gas Sand", 3: "Siltstone", 4: "Coal"}
CENTROIDS = {
    0: (108, 2.51, 0.33, np.log(3.5),   16, 0.080, 0.045, 0.40),
    1: (46,  2.28, 0.27, np.log(9.0),    18, 0.075, 0.045, 0.45),
    2: (43,  2.21, 0.21, np.log(15.0),   18, 0.085, 0.050, 0.55),
    3: (74,  2.40, 0.29, np.log(7.0),    21, 0.090, 0.050, 0.48),
    4: (25,  1.50, 0.50, np.log(120.0),  12, 0.100, 0.050, 0.50),   # Coal (new, rare)
}


def make_facies_with_coal(n=1600, seed=11, coal_p=0.03):
    """The chapter-17 four-facies set plus a rare Coal class (default ~3%)."""
    rng = np.random.default_rng(seed)
    p = np.array([0.41, 0.32, 0.07, 0.17, coal_p])
    p = p / p.sum()
    facies = rng.choice([0, 1, 2, 3, 4], size=n, p=p)
    GR = np.zeros(n); RHOB = np.zeros(n); NPHI = np.zeros(n); RT = np.zeros(n)
    for f, (gr, rhob, nphi, lnrt, grs, rhs, nps, rts) in CENTROIDS.items():
        m = facies == f; k = int(m.sum())
        GR[m]   = gr + rng.normal(0, grs, k)
        RHOB[m] = rhob + rng.normal(0, rhs, k)
        NPHI[m] = np.clip(nphi + rng.normal(0, nps, k), 0, 0.6)
        RT[m]   = np.clip(np.exp(lnrt + rng.normal(0, rts, k)), 0.3, 2000)
    return pd.DataFrame({"GR": GR, "RHOB": RHOB, "NPHI": NPHI, "RT": RT, "facies": facies})


# ── Constants (do not edit) ──────────────────────────────────────────────
FEATURE_COLS = ['GR', 'RHOB', 'NPHI', 'RT']
N_ESTIMATORS = 150
GAS = 2
COAL = 4


def evaluate_facies(df, seed=0):
    """Train a random forest on the 5-facies set and return per-class recall for
    the two RARE facies: Coal (a distinct signature) and Gas Sand (overlaps brine).
    Returns {'coal_recall': float, 'gas_recall': float}."""
    # TODO: X = df[FEATURE_COLS].values
    # TODO: y = df['facies'].values
    # TODO: X_tr, X_te, y_tr, y_te = train_test_split(
    # TODO:     X, y, test_size=0.25, random_state=seed, stratify=y)
    # TODO: rf = RandomForestClassifier(n_estimators=N_ESTIMATORS, random_state=seed)
    # TODO: rf.fit(X_tr, y_tr)
    # TODO: pred = rf.predict(X_te)
    # TODO: coal_recall = recall_score(y_te, pred, labels=[COAL], average="macro")
    # TODO: gas_recall = recall_score(y_te, pred, labels=[GAS], average="macro")
    # TODO: return {'coal_recall': coal_recall, 'gas_recall': gas_recall}
    return None


res = evaluate_facies(make_facies_with_coal())
coal_recall = None if res is None else res['coal_recall']
gas_recall = None if res is None else res['gas_recall']

print("Coal recall     :", coal_recall)
print("Gas Sand recall :", gas_recall)

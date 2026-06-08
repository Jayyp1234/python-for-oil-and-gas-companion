import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score
from sklearn.model_selection import train_test_split, cross_val_score, KFold


# ── Verified OML-58 log -> porosity generator (do not edit) ──────────────
def make_log_dataset(n=700, seed=42):
    """Synthetic-but-realistic logs -> core porosity for OML 58 wells.

    Rock properties (shale volume, porosity, fluid) drive the log responses,
    so recovering porosity from the logs is a real multi-log inverse problem -
    including the gas effect, where light hydrocarbon lowers both RHOB and NPHI.
    """
    rng = np.random.default_rng(seed)
    Vsh = np.clip(rng.beta(1.3, 3.2, n), 0, 1)                 # shale volume fraction
    depth = rng.uniform(8000, 11000, n)                        # ft
    phi = np.clip((0.33 - 0.020 * (depth - 8000) / 1000) * (1 - 0.9 * Vsh)
                  + rng.normal(0, 0.020, n), 0.02, 0.34)       # core porosity (the target)
    gas = (rng.random(n) < 0.18) & (Vsh < 0.35) & (phi > 0.14)  # gas-bearing clean sand
    rho_fl = np.where(gas, 0.35, 1.0)                          # fluid density (gas vs brine)
    rho_ma = 2.65 + 0.03 * Vsh                                 # matrix density (sand -> shale)
    RHOB = rho_ma * (1 - phi) + rho_fl * phi + rng.normal(0, 0.035, n)   # bulk density, g/cc
    NPHI = phi + 0.32 * Vsh - np.where(gas, 0.10, 0.0) + rng.normal(0, 0.022, n)  # neutron, v/v
    GR = 22 * (1 - Vsh) + 125 * Vsh + rng.normal(0, 7, n)      # gamma ray, gAPI
    RT = np.exp(rng.normal(0, 0.30, n)) * (1.5 + np.where(gas, 30, 7)
         * np.clip(0.30 - phi, 0, 1)) * (1 - 0.5 * Vsh) + 0.5  # deep resistivity, ohm-m
    RT = np.clip(RT, 0.3, 400)
    return pd.DataFrame({"GR": np.round(GR, 1), "RHOB": np.round(RHOB, 3),
                         "NPHI": np.round(NPHI, 3), "RT": np.round(RT, 2),
                         "PHI_core": np.round(phi, 4)})


# ── Evaluation constants (do not edit) ───────────────────────────────────
FEATURE_COLS = ["GR", "RHOB", "NPHI", "RT"]
N_ESTIMATORS = 150
TEST_SIZE = 0.25
SPLIT_SEED = 0


def evaluate_three_ways(df, seed=0):
    """Score the porosity model three ways on the same logs.

    Returns {'dishonest', 'honest_test', 'cv'}:
      dishonest   = R2 of a forest fit on FULL X,y and scored on that SAME X,y
                    (the data leak -- inflated)
      honest_test = R2 on a held-out 25% test split (a fresh forest on the train split)
      cv          = mean R2 over a 5-fold shuffled cross-validation
    """
    X = df[FEATURE_COLS].values
    y = df["PHI_core"].values

    # 1) Dishonest -- fit on the full data, score on that SAME data (the leak).
    rf_full = RandomForestRegressor(n_estimators=N_ESTIMATORS, random_state=seed)
    rf_full.fit(X, y)
    dishonest = r2_score(y, rf_full.predict(X))

    # 2) Honest -- a single held-out test split; a fresh forest on the train side.
    X_tr, X_te, y_tr, y_te = train_test_split(
        X, y, test_size=TEST_SIZE, random_state=seed)
    rf = RandomForestRegressor(n_estimators=N_ESTIMATORS, random_state=seed)
    rf.fit(X_tr, y_tr)
    honest_test = r2_score(y_te, rf.predict(X_te))

    # 3) Honest -- 5-fold shuffled cross-validation, averaged.
    cv = cross_val_score(
        RandomForestRegressor(n_estimators=N_ESTIMATORS, random_state=seed),
        X, y, cv=KFold(5, shuffle=True, random_state=0), scoring="r2").mean()

    return {"dishonest": dishonest, "honest_test": honest_test, "cv": cv}


evald = evaluate_three_ways(make_log_dataset())
dishonest_r2 = evald["dishonest"]
honest_test_r2 = evald["honest_test"]
cv_r2 = evald["cv"]

print("dishonest (same-data) R2:", dishonest_r2)
print("honest held-out test R2:", honest_test_r2)
print("5-fold CV R2:", cv_r2)

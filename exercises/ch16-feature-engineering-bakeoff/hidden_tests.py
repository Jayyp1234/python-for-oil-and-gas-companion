import numpy as np
from sklearn.model_selection import KFold
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from sklearn.metrics import r2_score

# ── (a) FRESH SEED: visible tests only ever used seed=42 ─────────────────
# A "return <constant dict>" cannot survive a different dataset.
_df7 = add_engineered_features(make_log_dataset(seed=7))
scores2 = bakeoff(_df7)
for _k in ("lin_raw", "lin_aug", "rf_raw", "rf_aug"):
    expect_true(_k in scores2, name=f"seed=7 bakeoff returns '{_k}'")
expect_true(0.80 < scores2["lin_raw"] < 0.99,
            name="seed=7 raw linear CV R2 is in the physical 0.8-0.99 band")

# ── The engineered feature must be the REAL thing, recomputed ────────────
# N_D_sep == NPHI - DPHI exactly; students can't fake the column.
_df42 = add_engineered_features(make_log_dataset(seed=42))
_dphi_ref = (2.65 - _df42["RHOB"].values) / (2.65 - 1.0)
_nd_ref = _df42["NPHI"].values - _dphi_ref
expect_true(np.allclose(_df42["N_D_sep"].values, _nd_ref, atol=1e-9),
            name="N_D_sep equals NPHI - DPHI exactly (independent recompute)",
            hint="N_D_sep is the neutron-density separation, NPHI minus density porosity.")
_logrt_ref = np.log10(_df42["RT"].values)
expect_true(np.allclose(_df42["logRT"].values, _logrt_ref, atol=1e-9),
            name="logRT equals log10(RT) exactly (independent recompute)")

# ── (b) INDEPENDENT RECOMPUTE of lin_raw with a manual 5-fold loop ───────
# Reproduce the CV from scratch over the SAME KFold splits and average r2.
# This forces a genuine cross-validated computation, not a memorised number.
def _manual_lin_raw(df):
    X = df[RAW_COLS].values
    y = df["PHI_core"].values
    kf = KFold(5, shuffle=True, random_state=0)
    fold_r2 = []
    for tr, te in kf.split(X):
        pipe = make_pipeline(StandardScaler(), LinearRegression())
        pipe.fit(X[tr], y[tr])
        fold_r2.append(r2_score(y[te], pipe.predict(X[te])))
    return float(np.mean(fold_r2))

_scores42 = bakeoff(_df42)
expect(_scores42["lin_raw"], _manual_lin_raw(_df42), tol={"rel": 1e-6},
       name="lin_raw matches an independent manual 5-fold CV recompute",
       hint="Each score is cross_val_score(...).mean() over KFold(5, shuffle=True, random_state=0).")

# ── (c) THE KEY RELATIONSHIP the exercise teaches ────────────────────────
# Feature engineering lifts the LINEAR model more than the forest: the forest
# already reads the logs jointly through its splits, while a linear model needs
# the explicit RHOB*NPHI interaction product to catch the gas effect.
_lin_lift42 = _scores42["lin_aug"] - _scores42["lin_raw"]
_rf_lift42 = _scores42["rf_aug"] - _scores42["rf_raw"]
expect_true(_lin_lift42 > _rf_lift42,
            name="seed=42: engineering helps the linear model more than the forest")
expect_true(_lin_lift42 > 0.003,
            name="seed=42: the RHOB*NPHI interaction gives the linear model a real lift",
            hint="The centered density-neutron product is signal a linear model cannot form alone.")

# Same inequality must hold on the fresh seed-7 dataset.
_lin_lift7 = scores2["lin_aug"] - scores2["lin_raw"]
_rf_lift7 = scores2["rf_aug"] - scores2["rf_raw"]
expect_true(_lin_lift7 > _rf_lift7,
            name="seed=7: engineering still helps the linear model more than the forest")
expect_true(_lin_lift7 > 0.003,
            name="seed=7: the linear lift is real on a fresh dataset too")

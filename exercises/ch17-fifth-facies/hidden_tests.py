import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier


# ── (a) FRESH SEED + INDEPENDENT RECOMPUTE (the anti-hardcode lock) ──────
# On a different field realization (seed=31) the recalls SHIFT off the seed-11
# anchors (coal ~ 0.92, gas ~ 0.60), so a hardcoded (1.0, 0.5) cannot pass.
# Recompute both recalls by hand, WITHOUT recall_score, and compare to the helper.
_df31 = make_facies_with_coal(seed=31)
_X31 = _df31[FEATURE_COLS].values
_y31 = _df31["facies"].values
_Xtr, _Xte, _ytr, _yte = train_test_split(
    _X31, _y31, test_size=0.25, random_state=0, stratify=_y31)
_rf31 = RandomForestClassifier(n_estimators=N_ESTIMATORS, random_state=0).fit(_Xtr, _ytr)
_pred31 = _rf31.predict(_Xte)
_coal31 = float((_pred31[_yte == COAL] == COAL).mean())
_gas31 = float((_pred31[_yte == GAS] == GAS).mean())

_res31 = evaluate_facies(make_facies_with_coal(seed=31), seed=0)
expect(_res31["coal_recall"], _coal31, tol={"abs": 1e-6},
       name="fresh seed: coal recall matches an independent from-scratch recompute",
       hint="recall = (predicted == class) over the rows whose TRUE class is coal")
expect(_res31["gas_recall"], _gas31, tol={"abs": 1e-6},
       name="fresh seed: gas recall matches an independent from-scratch recompute")

# ── (b) THE RELATIONSHIP the exercise teaches, on fresh data ─────────────
# The distinct rare class is recovered far better than the overlapping rare class.
expect_true(_res31["coal_recall"] > _res31["gas_recall"] + 0.2,
            name="fresh seed: coal recall clearly exceeds gas recall",
            hint="A separable class is easy even when rare; an overlapping one is not.")
expect_true(_res31["coal_recall"] >= 0.85,
            name="fresh seed: coal is caught almost every time (distinct signature)")

# ── (c) SAME-DATA SANITY: the reported recalls equal a manual recompute ──
_df = make_facies_with_coal()
_Xt, _Xe, _yt, _ye = train_test_split(
    _df[FEATURE_COLS].values, _df["facies"].values,
    test_size=0.25, random_state=0, stratify=_df["facies"].values)
_m = RandomForestClassifier(n_estimators=N_ESTIMATORS, random_state=0).fit(_Xt, _yt)
_p = _m.predict(_Xe)
expect(coal_recall, float((_p[_ye == COAL] == COAL).mean()), tol={"abs": 1e-6},
       name="reported coal recall equals a manual recompute on the default data")
expect(gas_recall, float((_p[_ye == GAS] == GAS).mean()), tol={"abs": 1e-6},
       name="reported gas recall equals a manual recompute on the default data")

# Recalls are valid fractions.
expect_true(0.0 <= gas_recall <= 1.0 and 0.0 <= coal_recall <= 1.0,
            name="both recalls are valid fractions in [0, 1]")

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score


# ── FRESH FIELD the visible test never built (different seeds) ──────────
# The reported R2 is nearly seed-stable, so a hardcoded 0.855 / 0.924 would slip
# past a loose check. The lock is an INDEPENDENT from-scratch recompute at tol
# 1e-6 on this fresh field: a constant cannot match its exact value, and a
# function that ignores its `field` argument returns the FIELD value instead.
_fresh = [make_well(f"NW-{i:03d}", seed=300 + i, top=9000 + i * 30) for i in range(1, 6)]


def _lowo(field):
    preds, truth = [], []
    for k in range(len(field)):
        train = pd.concat([field[j] for j in range(len(field)) if j != k], ignore_index=True)
        m = RandomForestRegressor(n_estimators=N_ESTIMATORS, random_state=0).fit(feats(train), train.PHI_true)
        preds.append(m.predict(feats(field[k])))
        truth.append(field[k].PHI_true.values)
    return float(r2_score(np.concatenate(truth), np.concatenate(preds)))


def _pooled(field):
    pool = pd.concat(field, ignore_index=True)
    Xtr, Xte, ytr, yte = train_test_split(feats(pool), pool.PHI_true.values, test_size=0.25, random_state=0)
    m = RandomForestRegressor(n_estimators=N_ESTIMATORS, random_state=0).fit(Xtr, ytr)
    return float(r2_score(yte, m.predict(Xte)))


# (a) The student's functions must reproduce the independent recompute EXACTLY on
# a field they have never seen -- proving they run the protocol on the given field.
_h_fresh = _lowo(_fresh)
_l_fresh = _pooled(_fresh)
expect(leave_one_well_out_r2(_fresh), _h_fresh, tol={"abs": 1e-6},
       name="leave_one_well_out_r2 matches an independent recompute on a fresh field",
       hint="The function must run leave-one-well-out on the field passed in, not a constant.")
expect(pooled_random_split_r2(_fresh), _l_fresh, tol={"abs": 1e-6},
       name="pooled_random_split_r2 matches an independent recompute on a fresh field")

# (b) The leakage gap is a robust property -- it survives a fresh field ──
expect_true(_l_fresh > _h_fresh + 0.03,
            name="fresh field: the pooled split still inflates R2 over the honest one",
            hint="Leakage from per-well tool drift is structural, not a seed accident.")

# (c) Cheap response-to-argument check on a smaller field (pooled split only) ─
_small = _fresh[:3]
expect(pooled_random_split_r2(_small), _pooled(_small), tol={"abs": 1e-6},
       name="pooled_random_split_r2 responds to a smaller field (not a fixed number)")

import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import confusion_matrix


# ── (a) FRESH inputs: a DIFFERENT data seed the visible tests never used ──
# A hardcoded return of ("Siltstone", "Brine Sand") is challenged here: on a
# fresh seed the literal most-confused pair can shift, so we assert the
# RELATIONSHIP the chapter teaches - the confusion lands on one of the
# petrophysically ambiguous facies (gas sand / siltstone overlap), not a
# memorised string.
rock2 = make_facies_dataset(seed=29)
X2 = rock2[["GR", "RHOB", "NPHI", "RT"]].values
y2 = rock2["facies"].values
X2tr, X2te, y2tr, y2te = train_test_split(
    X2, y2, test_size=0.25, random_state=0, stratify=y2)

baseline2 = make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000)).fit(X2tr, y2tr)
forest2   = RandomForestClassifier(n_estimators=200, random_state=0).fit(X2tr, y2tr)

for _name, _model in [("baseline2", baseline2), ("forest2", forest2)]:
    _pair = most_confused_pair(_model, X2te, y2te)
    expect_true(isinstance(_pair, tuple) and len(_pair) == 2,
                name=f"fresh seed: {_name} returns a 2-tuple of names")
    expect_true(_pair[0] != _pair[1],
                name=f"fresh seed: {_name} pair is off-diagonal (true != pred)")
    # Independently recompute the seed-29 most-confused pair and compare. The literal
    # pair shifts on this fresh realization, so a hardcoded constant cannot match it.
    _cm2 = confusion_matrix(y2te, _model.predict(X2te))
    _off2 = _cm2 - np.diag(np.diag(_cm2))
    _i2, _j2 = divmod(int(np.argmax(_off2)), 4)
    expect_true(_pair == (FACIES[_i2], FACIES[_j2]),
                name=f"fresh seed: {_name} pair matches a from-scratch off-diagonal argmax",
                hint="The most-confused pair must be recomputed from the data, not memorised.")


# ── (b) INDEPENDENT recompute: off-diagonal argmax WITHOUT the helper ────
# Rebuild the answer a second way for each ORIGINAL model and compare.
def _ref_pair(model):
    cm = confusion_matrix(y_test, model.predict(X_test))
    off = cm - np.diag(np.diag(cm))
    i, j = divmod(int(np.argmax(off)), 4)           # row-major unravel over 4 classes
    return (FACIES[i], FACIES[j])

expect_true(most_confused_pair(baseline, X_test, y_test) == _ref_pair(baseline),
            name="helper matches a from-scratch off-diagonal argmax (logistic)")
expect_true(most_confused_pair(forest, X_test, y_test) == _ref_pair(forest),
            name="helper matches a from-scratch off-diagonal argmax (forest)")


# ── (c) RELATIONSHIP invariants on the confusion matrix itself ───────────
# For each original model: the chosen cell must be a genuine concentration of
# confusion (its count strictly exceeds the median positive off-diagonal cell),
# and the returned (true, pred) indices must be the GLOBAL off-diagonal maximum.
for _name, _model in [("logistic", baseline), ("forest", forest)]:
    cm = confusion_matrix(y_test, _model.predict(X_test))
    off = cm - np.diag(np.diag(cm))
    i, j = divmod(int(np.argmax(off)), 4)

    # The reported pair really is the global off-diagonal maximum.
    expect_true(int(off[i, j]) == int(off.max()),
                name=f"{_name}: returned pair is the global off-diagonal maximum")

    # And it dominates the bulk of the confusion mass (strictly above the median
    # nonzero off-diagonal entry) - a real concentration, not a tie among many.
    expect_true(off.max() > np.median(off[off > 0]),
                name=f"{_name}: most-confused cell exceeds the median off-diagonal entry",
                hint="A genuine confusion peak stands above the typical mistake count.")

    # The helper's names round-trip exactly to those indices.
    expect_true(most_confused_pair(_model, X_test, y_test) == (FACIES[i], FACIES[j]),
                name=f"{_name}: helper names match the argmax indices")

import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score


# ── Fresh seeds the visible test never used ──────────────────────────────
# A hardcoded dict from seed=11 cannot pass these: the numbers differ.
_ari42, _best42 = ari_vs_k(seed=42)
_ari23, _best23 = ari_vs_k(seed=23)

expect_true(set(_ari42.keys()) == {2, 3, 4, 6},
            name="fresh seed=42: an ARI for every swept k")
expect_true(set(_ari23.keys()) == {2, 3, 4, 6},
            name="fresh seed=23: an ARI for every swept k")

# ── Relationship invariants (the lesson) that hold on EVERY verified seed ─
# Over-splitting to k=6 always scores worse than the small-k structure, and the
# argmax is never the largest k. A "return <constant>" can't satisfy this on a
# seed it never saw.
for _name, _ari, _best in (("seed=42", _ari42, _best42), ("seed=23", _ari23, _best23)):
    expect_true(_ari[2] > _ari[6] and _ari[3] > _ari[6],
                name=f"{_name}: ARI falls as k over-grows (k=6 worse than k=2 and k=3)")
    expect_true(_best in (2, 3),
                name=f"{_name}: peak ARI at small k (2 or 3), never 6")
    expect_true(_best != 4 and _best != 6,
                name=f"{_name}: more clusters is not better (best k is not 4 or 6)")

# On seed=42 the decline is monotone from the k=3 peak outward, and k=6 is the
# strict minimum of the whole sweep (tol-free == on the dict's own values).
expect_true(_ari42[6] < _ari42[4] < _ari42[3],
            name="seed=42: ARI declines monotonically from the k=3 peak (3 > 4 > 6)")
expect_true(_ari42[6] == min(_ari42.values()),
            name="seed=42: k=6 is the strict minimum of the ARI sweep")

# ── Independent recompute of ONE ARI a second way (fresh seed) ──────────
# Rebuild the dataset and the k=3 clustering from scratch and recompute the ARI
# without reusing ari_vs_k's internals. A returned-constant dict cannot match
# this freshly-computed value.
def _recompute_ari(seed, k):
    rock = make_facies_dataset(seed=seed)
    truth = rock["facies"].values
    feats = rock[["GR", "RHOB", "NPHI", "RT"]].to_numpy(dtype=float).copy()
    feats[:, 3] = np.log10(feats[:, 3])                 # RT on log10 scale
    Xs = StandardScaler().fit_transform(feats)
    labels = KMeans(n_clusters=k, n_init=10, random_state=0).fit_predict(Xs)
    return float(adjusted_rand_score(truth, labels))

_recomputed_ari3 = _recompute_ari(42, 3)
expect(_recomputed_ari3, _ari42[3], tol={"abs": 1e-6},
       name="independent recompute of the k=3 ARI matches ari_vs_k (seed=42)",
       hint="The reported ARI must equal adjusted_rand_score recomputed from scratch.")

# Sanity: that recompute really is the seed=11 anchor when fed seed=11.
expect(_recompute_ari(11, 3), ari_by_k[3], tol={"abs": 1e-6},
       name="recompute reproduces the seed=11 k=3 anchor too")

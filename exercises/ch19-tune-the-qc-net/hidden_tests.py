import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler


# ── (a) DIFFERENT GRID + FRESH SEED -- the anti-hardcode lock ────────────
# A solution that returns a dict hardcoded to the visible grid/seed cannot pass:
# the keys differ and the values are recomputed below from scratch.
_grid = (0.03, 0.07, 0.11)
_seed = 7
_sweep, _lowest = qc_sweep(contaminations=_grid, seed=_seed)

expect_true(set(_sweep.keys()) == {0.03, 0.07, 0.11},
            name="fresh grid: a row for each requested contamination (not the visible grid)",
            hint="qc_sweep must respond to its `contaminations` argument, not ignore it.")

# ── (b) INDEPENDENT FROM-SCRATCH RECOMPUTE on the fresh grid/seed ────────
# Rebuild the broken well, the features, and the isolation forest by hand and
# recompute every reported integer. A returned constant cannot match these.
_new = broken_well(seed=_seed)
_X = StandardScaler().fit_transform(
    np.column_stack([_new.GR, _new.RHOB, _new.NPHI, np.log10(_new.RT)]))
_bad = set(sum(FAULTS.values(), []))
for _c in _grid:
    _flag = IsolationForest(contamination=_c, random_state=0).fit(_X).predict(_X) == -1
    _fc = int(sum(any(_flag[r] for r in rows) for rows in FAULTS.values()))
    _fa = int(sum(_flag[i] and i not in _bad for i in range(len(_new))))
    _nf = int(_flag.sum())
    _k = round(float(_c), 3)
    expect(_sweep[_k]["faults_caught"], _fc, tol={"abs": 0},
           name=f"fresh seed c={_k}: faults_caught matches an independent recompute")
    expect(_sweep[_k]["false_alarms"], _fa, tol={"abs": 0},
           name=f"fresh seed c={_k}: false_alarms matches an independent recompute")
    expect(_sweep[_k]["n_flag"], _nf, tol={"abs": 0},
           name=f"fresh seed c={_k}: n_flag matches an independent recompute")

# ── (c) RELATIONSHIP INVARIANTS that hold on every realization ──────────
_fa_seq = [_sweep[round(float(c), 3)]["false_alarms"] for c in _grid]
_nf_seq = [_sweep[round(float(c), 3)]["n_flag"] for c in _grid]
expect_true(all(b >= a for a, b in zip(_fa_seq, _fa_seq[1:])),
            name="fresh seed: false alarms never fall as contamination rises")
expect_true(all(b > a for a, b in zip(_nf_seq, _nf_seq[1:])),
            name="fresh seed: total flagged samples strictly increase with contamination")

# ── (d) lowest_c is genuinely the smallest all-four-caught setting ──────
_hits = [c for c in (0.03, 0.07, 0.11) if _sweep[c]["faults_caught"] == 4]
if _hits:
    expect(_lowest, float(min(_hits)), tol={"abs": 0},
           name="fresh seed: lowest_c is the smallest contamination that catches all four")
else:
    expect_true(_lowest is None,
                name="fresh seed: lowest_c is None when no setting catches all four")

# ── (e) Same-seed sanity: the recompute reproduces the visible anchors ──
_anchor = broken_well(seed=42)
_Xa = StandardScaler().fit_transform(
    np.column_stack([_anchor.GR, _anchor.RHOB, _anchor.NPHI, np.log10(_anchor.RT)]))
_fl = IsolationForest(contamination=0.04, random_state=0).fit(_Xa).predict(_Xa) == -1
_fa42 = int(sum(_fl[i] and i not in _bad for i in range(len(_anchor))))
expect(sweep[0.04]["false_alarms"], _fa42, tol={"abs": 0},
       name="visible c=0.04 false_alarms equals a from-scratch recompute on seed 42")

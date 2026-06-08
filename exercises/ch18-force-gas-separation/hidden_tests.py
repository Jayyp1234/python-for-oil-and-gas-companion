import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans


# ── Fresh seeds the visible tests never used ─────────────────────────────
# A "return a hardcoded tuple" cannot pass these -- the numbers differ per seed.
_ari_raw7, _ari_eng7, _gp_raw7, _gp_eng7 = compare_clustering(seed=7)
_ari_raw23, _ari_eng23, _gp_raw23, _gp_eng23 = compare_clustering(seed=23)

for _gp_raw, _gp_eng, _ari_raw, _ari_eng, _s in [
    (_gp_raw7, _gp_eng7, _ari_raw7, _ari_eng7, 7),
    (_gp_raw23, _gp_eng23, _ari_raw23, _ari_eng23, 23),
]:
    expect_true(0.0 <= _gp_eng <= 1.0,
                name=f"seed={_s}: engineered gas purity is a valid fraction")
    expect_true(_ari_raw > 0.25,
                name=f"seed={_s}: raw clustering still recovers real structure")
    # CORE TEACHING INVARIANT: the physics feature reliably lifts gas purity.
    expect_true(_gp_eng > _gp_raw + 0.01,
                name=f"seed={_s}: density-neutron feature raises gas-cluster purity",
                hint="The engineered separation should carve out a PURER gas cluster.")
    # The engineered gas cluster sits well above the 7% gas base rate.
    expect_true(_gp_eng > 0.25,
                name=f"seed={_s}: engineered gas cluster is far above the 7% base rate")


# ── Independent recompute (seed=7) -- rebuild the engineered purity from scratch ─
# Reproduce make_facies_dataset + the separation feature + the scaled/weighted
# matrix + KMeans + the max-over-clusters gas purity WITHOUT calling the student's
# helper, and require an exact match. A constant cannot survive this.
FACIES_REF = {0: "Shale", 1: "Brine Sand", 2: "Gas Sand", 3: "Siltstone"}
CENTROIDS_REF = {0: (108, 2.51, 0.33, np.log(3.5),  16, 0.080, 0.045, 0.40),
                 1: (46,  2.28, 0.27, np.log(9.0),   18, 0.075, 0.045, 0.45),
                 2: (43,  2.21, 0.21, np.log(15.0),  18, 0.085, 0.050, 0.55),
                 3: (74,  2.40, 0.29, np.log(7.0),   21, 0.090, 0.050, 0.48)}


def _make_ref(n=1500, seed=11):
    rng = np.random.default_rng(seed)
    facies = rng.choice([0, 1, 2, 3], size=n, p=[0.42, 0.33, 0.07, 0.18])
    GR = np.zeros(n); RHOB = np.zeros(n); NPHI = np.zeros(n); RT = np.zeros(n)
    for f, (gr, rhob, nphi, lnrt, grs, rhs, nps, rts) in CENTROIDS_REF.items():
        m = facies == f; k = int(m.sum())
        GR[m]   = gr + rng.normal(0, grs, k)
        RHOB[m] = rhob + rng.normal(0, rhs, k)
        NPHI[m] = np.clip(nphi + rng.normal(0, nps, k), 0, 0.55)
        RT[m]   = np.clip(np.exp(lnrt + rng.normal(0, rts, k)), 0.3, 600)
    return GR, RHOB, NPHI, RT, facies


_GR, _RHOB, _NPHI, _RT, _fac = _make_ref(seed=7)
_logRT = np.log10(_RT)
_logs = np.column_stack([_GR, _RHOB, _NPHI, _logRT])
_sep = (2.65 - _RHOB) / (2.65 - 1.0) - _NPHI            # density-neutron separation
_stacked = np.column_stack([_logs, _sep])
_Xeng = StandardScaler().fit_transform(_stacked)
_Xeng[:, -1] *= 3.0
_km = KMeans(n_clusters=4, n_init=10, random_state=0).fit(_Xeng)


def _purity_from_scratch(labels, facies):
    is_gas = facies == 2
    best = 0.0
    for c in np.unique(labels):
        msk = labels == c
        sz = int(msk.sum())
        if sz == 0:
            continue
        best = max(best, int((is_gas & msk).sum()) / sz)
    return best


_gp_eng7_recomputed = _purity_from_scratch(_km.labels_, _fac)
expect(_gp_eng7_recomputed, _gp_eng7, tol={"abs": 1e-6},
       name="engineered gas purity (seed=7) matches an independent from-scratch recompute",
       hint="The returned number is the genuine clustering purity, not a constant.")


# ── The physics that makes the feature work: sep ordering by facies ──────
# On FRESH data (seed=23), the mean separation must rank gas > brine sand > shale,
# because gas suppresses RHOB and NPHI together (large sep), shale does neither.
_GR2, _RHOB2, _NPHI2, _RT2, _fac2 = _make_ref(seed=23)
_sep2 = (2.65 - _RHOB2) / (2.65 - 1.0) - _NPHI2
_mean_gas = float(_sep2[_fac2 == 2].mean())
_mean_brine = float(_sep2[_fac2 == 1].mean())
_mean_shale = float(_sep2[_fac2 == 0].mean())
expect_true(_mean_gas > _mean_brine > _mean_shale,
            name="separation feature ranks gas > brine sand > shale (the physics)",
            hint="Gas raises density-neutron separation; shale lowers it.")

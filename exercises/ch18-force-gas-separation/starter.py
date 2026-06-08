import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score


# ── Verified Chapter 18 facies generator + constants (do not edit) ───────
FACIES = {0: "Shale", 1: "Brine Sand", 2: "Gas Sand", 3: "Siltstone"}
CENTROIDS = {0: (108, 2.51, 0.33, np.log(3.5),  16, 0.080, 0.045, 0.40),
             1: (46,  2.28, 0.27, np.log(9.0),   18, 0.075, 0.045, 0.45),
             2: (43,  2.21, 0.21, np.log(15.0),  18, 0.085, 0.050, 0.55),
             3: (74,  2.40, 0.29, np.log(7.0),   21, 0.090, 0.050, 0.48)}

def make_facies_dataset(n=1500, seed=11):
    """The Chapter 17 facies set: four logs with a hidden true rock type."""
    rng = np.random.default_rng(seed)
    facies = rng.choice([0, 1, 2, 3], size=n, p=[0.42, 0.33, 0.07, 0.18])
    GR = np.zeros(n); RHOB = np.zeros(n); NPHI = np.zeros(n); RT = np.zeros(n)
    for f, (gr, rhob, nphi, lnrt, grs, rhs, nps, rts) in CENTROIDS.items():
        m = facies == f; k = int(m.sum())
        GR[m]   = gr + rng.normal(0, grs, k)
        RHOB[m] = rhob + rng.normal(0, rhs, k)
        NPHI[m] = np.clip(nphi + rng.normal(0, nps, k), 0, 0.55)
        RT[m]   = np.clip(np.exp(lnrt + rng.normal(0, rts, k)), 0.3, 600)
    return pd.DataFrame({"GR": GR, "RHOB": RHOB, "NPHI": NPHI, "RT": RT, "facies": facies})


# ── Embedded clustering constants (use these exactly) ────────────────────
K = 4                # number of clusters
N_INIT = 10          # KMeans restarts
RANDOM_STATE = 0     # deterministic KMeans
RHO_MATRIX = 2.65    # matrix (grain) density for density porosity, g/cc
RHO_FLUID = 1.0      # fluid density for density porosity, g/cc
SEP_WEIGHT = 3.0     # up-weight the rare gas separation signal after scaling


def compare_clustering(seed=11):
    """Cluster the four standardised logs with KMeans(k=4) two ways -- on the raw
    logs, and on the logs PLUS a physics density-neutron separation feature --
    and score both against the hidden true facies."""
    # TODO 1: rock = make_facies_dataset(seed=seed); true_facies = rock['facies'].values
    # TODO 2: logs = rock[['GR','RHOB','NPHI','RT']].copy(); logs['RT'] = np.log10(logs['RT'])
    # TODO 3 (RAW):  X_raw = StandardScaler().fit_transform(logs.values)
    #                km_raw = KMeans(n_clusters=K, n_init=N_INIT, random_state=RANDOM_STATE).fit(X_raw)
    #                ari_raw = adjusted_rand_score(true_facies, km_raw.labels_)
    # TODO 4 (FEATURE): phi_d = (RHO_MATRIX - logs['RHOB'].values) / (RHO_MATRIX - RHO_FLUID)
    #                   sep = phi_d - logs['NPHI'].values
    # TODO 5 (ENG):  stack the 4 logs + sep, standardise the 5 columns, then
    #                multiply ONLY the last (sep) column by SEP_WEIGHT -> X_eng
    #                km_eng = KMeans(n_clusters=K, n_init=N_INIT, random_state=RANDOM_STATE).fit(X_eng)
    #                ari_eng = adjusted_rand_score(true_facies, km_eng.labels_)
    # TODO 6 (PURITY): for a label array, max over clusters of
    #                  (members with facies==2) / (cluster size)
    #                  -> gas_purity_raw, gas_purity_eng
    # TODO 7: return (float(ari_raw), float(ari_eng),
    #                 float(gas_purity_raw), float(gas_purity_eng))
    return None, None, None, None


ari_raw, ari_engineered, gas_purity_raw, gas_purity_engineered = compare_clustering(11)

print("raw-log ARI:        ", ari_raw)
print("engineered ARI:     ", ari_engineered)
print("gas purity (raw):   ", gas_purity_raw)
print("gas purity (eng):   ", gas_purity_engineered)

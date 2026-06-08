# Hints

## Hint 1

Build the data and the raw path first. Make the dataset, set aside the answer
key, take the four logs, and put resistivity on its log scale before scaling:

```python
rock = make_facies_dataset(seed=seed)
true_facies = rock["facies"].values            # never fit on this
logs = rock[["GR", "RHOB", "NPHI", "RT"]].copy()
logs["RT"] = np.log10(logs["RT"])
X_raw = StandardScaler().fit_transform(logs.values)
km_raw = KMeans(n_clusters=K, n_init=N_INIT, random_state=RANDOM_STATE).fit(X_raw)
ari_raw = adjusted_rand_score(true_facies, km_raw.labels_)
```

## Hint 2

The engineered feature is a density–neutron *separation*. Gas suppresses RHOB
(so density porosity `phi_d` rises) and suppresses NPHI, so the gap between them
spikes in gas:

```python
phi_d = (RHO_MATRIX - logs["RHOB"].values) / (RHO_MATRIX - RHO_FLUID)
sep = phi_d - logs["NPHI"].values
```

Then stack the four logs and `sep`, **standardise the 5-column matrix**, and only
afterwards up-weight the last column so the rare gas signal is not drowned out:

```python
X_eng = StandardScaler().fit_transform(np.column_stack([logs.values, sep]))
X_eng[:, -1] *= SEP_WEIGHT
```

Fit a second `KMeans` (same `K`, `N_INIT`, `RANDOM_STATE`) on `X_eng`.

## Hint 3

Gas-cluster purity = over the four clusters, the *best* fraction that is truly
gas sand (`facies == 2`):

```python
def _purity(labels, true_facies):
    is_gas = np.asarray(true_facies) == 2
    best = 0.0
    for c in np.unique(labels):
        m = labels == c
        if m.sum():
            best = max(best, int((is_gas & m).sum()) / int(m.sum()))
    return best
```

Return `(float(ari_raw), float(ari_eng), float(gas_purity_raw), float(gas_purity_eng))`,
then unpack `compare_clustering(11)` into the four module names. Expect the
engineered ARI to dip slightly while the engineered gas purity *rises*. That
purity lift is the whole point.

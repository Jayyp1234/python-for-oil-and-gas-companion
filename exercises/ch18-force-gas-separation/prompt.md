## Exercise 18.1: Force the Gas Sand to Separate
The clustering could not isolate the gas sand from log overlap alone. Engineer one new feature that captures the gas signature directly (for example a density–neutron separation term, large where gas suppresses both curves) add it to the clustering inputs, recluster at k=4, and report the new ARI and the gas sand's cluster purity. Does a physics-informed feature do for clustering what the threshold did for classification in Chapter 17?

---

In the chapter, K-means on the four standardised logs could not isolate the
**gas sand** (facies `2`, only ~7% of the rock); its log signature overlaps
brine sand and siltstone too much. Here you carve it out the way a
petrophysicist would: with **physics**, not more clusters.

The verified `make_facies_dataset` generator and the `FACIES` / `CENTROIDS`
constants from the chapter are embedded for you. **Do not modify them.** Write
**one** function that clusters the logs two ways and scores both against the
hidden true facies (the answer key; no model may be *fit* on it):

```python
def compare_clustering(seed=11):
    """Cluster the four standardised logs with KMeans(k=4) two ways -- on the raw
    logs, and on the logs PLUS a physics density-neutron separation feature --
    and score both against the hidden true facies."""
```

Use these embedded constants exactly:

- `K = 4` clusters, `N_INIT = 10`, `RANDOM_STATE = 0` for **every** `KMeans`.
- `RHO_MATRIX = 2.65`, `RHO_FLUID = 1.0` for the density porosity.
- `SEP_WEIGHT = 3.0`: the separation feature is scaled up by this factor *after*
  standardisation so its rare-but-real gas signal is not drowned out by the four
  bulk logs.

**The exact procedure:**

1. `rock = make_facies_dataset(seed=seed)`; `true_facies = rock['facies'].values`.
2. `logs = rock[['GR','RHOB','NPHI','RT']].copy()`; then
   `logs['RT'] = np.log10(logs['RT'])` (cluster resistivity on its log scale,
   exactly as the chapter does).
3. **RAW path:** `X_raw = StandardScaler().fit_transform(logs.values)`;
   `km_raw = KMeans(n_clusters=K, n_init=N_INIT, random_state=RANDOM_STATE).fit(X_raw)`;
   `ari_raw = adjusted_rand_score(true_facies, km_raw.labels_)`.
4. **Engineered feature:**
   `phi_d = (RHO_MATRIX - logs['RHOB'].values) / (RHO_MATRIX - RHO_FLUID)`;
   `sep = phi_d - logs['NPHI'].values`, the density–neutron separation, large
   where gas suppresses both `RHOB` and `NPHI` together.
5. **ENGINEERED path:** stack the 4 logs and `sep` into a 5-column matrix,
   standardise it, then multiply **only** the last (`sep`) column by
   `SEP_WEIGHT` → `X_eng`; fit
   `km_eng = KMeans(n_clusters=K, n_init=N_INIT, random_state=RANDOM_STATE)`;
   `ari_eng = adjusted_rand_score(true_facies, km_eng.labels_)`.
6. **Gas-sand cluster purity** (write a small helper): for a label array, over
   the 4 clusters compute `(members that are true gas sand, facies==2) / (cluster size)`
   and return the **max over clusters**: the purity of the cluster that best
   captures the gas sand. Compute `gas_purity_raw` from `km_raw.labels_` and
   `gas_purity_eng` from `km_eng.labels_`.
7. `return (ari_raw, ari_engineered, gas_purity_raw, gas_purity_engineered)`:
   all four as plain Python floats.

Then, at module level, assign these **exact** output variable names:

```python
ari_raw, ari_engineered, gas_purity_raw, gas_purity_engineered = compare_clustering(11)
```

> **Think about it:** the physics feature does for clustering what the threshold
> did for classification in Chapter 17; it carves out a markedly **purer** gas
> cluster (`gas_purity_engineered > gas_purity_raw`, reliably). The honest twist
> you must report: this can *lower* the global ARI, because forcing out a rare
> 7%-facies cluster trades away some of the broad shale-vs-sand structure that
> dominates the variance. Both numbers come back; the real, reproducible win is
> the **purity lift**, not the global ARI.

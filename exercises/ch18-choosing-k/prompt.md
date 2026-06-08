## Exercise 18.2: The Cost of Choosing k Wrong
Cluster the logs at k=2, 3, 4, and 6, and for each compute the ARI against the true facies. Plot ARI versus k. Where does agreement peak, and does it match what the silhouette score recommended? Explain to a geologist why the "best" k by silhouette is not always the most *useful* k for naming rock.

---

The chapter chose **k** with the silhouette score and the elbow plot. Here you
ask the sharper, label-aware question those diagnostics cannot: **how good is
each k at actually recovering the rock?** You sweep several k, score each
clustering against the *hidden* true facies with the adjusted Rand index (ARI),
and watch the score peak at a small k and then collapse as you over-split.

The verified `make_facies_dataset` generator and its `FACIES` / `CENTROIDS`
constants are embedded for you under a **do-not-edit** banner; use them exactly
as given; do not re-derive the physics or change the seeds.

Write **one function**:

```python
def ari_vs_k(seed=11, ks=(2, 3, 4, 6)):
    '''Cluster the standardised logs at several k and score each against the
    hidden true facies, to show that more clusters is NOT better.'''
```

**Embedded constants (use these exactly):**

- The k values to sweep are exactly `KS = (2, 3, 4, 6)` (the default `ks`).
- Every `KMeans` uses `n_init=10, random_state=0`.
- Cluster resistivity on the **log10** scale, exactly as in the chapter.

**Exact procedure:**

1. `rock = make_facies_dataset(seed=seed)`; `true_facies = rock['facies'].values`.
2. `logs = rock[['GR','RHOB','NPHI','RT']].copy()`; `logs['RT'] = np.log10(logs['RT'])`;
   `X = StandardScaler().fit_transform(logs.values)`.
3. For each `k` in `ks`: `km = KMeans(n_clusters=k, n_init=10, random_state=0).fit(X)`;
   record `adjusted_rand_score(true_facies, km.labels_)`.
4. Build `ari_by_k` = a dict `{k: ari}` with **int** keys and **plain Python
   float** values, and `best_k` = the k with the **maximum** ARI
   (use `max(ari_by_k, key=ari_by_k.get)`).
5. `return (ari_by_k, best_k)`.

Then, at module level, call it once and unpack into the **exact** names the
tests read:

```python
ari_by_k, best_k = ari_vs_k(11)
```

> **Think about it:** ARI peaks at a *small* k (2 or 3; shale-vs-reservoir is
> the data's real signal) and falls hard as k grows to 6, even though k=6 makes
> *more* clusters. The silhouette's favourite (k=2, from the chapter) is not
> always the most useful for *naming* rock. We cluster at k=3 anyway to keep an
> interpretable sand split. Why does adding clusters past the real structure
> *destroy* agreement with the truth instead of improving it?

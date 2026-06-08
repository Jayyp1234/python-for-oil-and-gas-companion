# Hints

## Hint 1

This is the chapter's preparation, repeated inside a loop over k. Build the
features once: take the four logs, replace `RT` with `np.log10(RT)`, and
standardise with `StandardScaler().fit_transform(...)`. Set the true facies
aside *only* to score; never feed it to KMeans:
```python
rock = make_facies_dataset(seed=seed)
true_facies = rock['facies'].values
logs = rock[['GR', 'RHOB', 'NPHI', 'RT']].copy()
logs['RT'] = np.log10(logs['RT'])
X = StandardScaler().fit_transform(logs.values)
```

## Hint 2

Loop over `ks`, fit KMeans at each k, and score it against the hidden truth with
the adjusted Rand index. Use **int** keys and **plain float** values so the dict
compares cleanly:
```python
ari_by_k = {}
for k in ks:
    km = KMeans(n_clusters=k, n_init=10, random_state=0).fit(X)
    ari_by_k[int(k)] = float(adjusted_rand_score(true_facies, km.labels_))
```
Every KMeans must use `n_init=10, random_state=0`; that is what makes your
numbers reproducible against the anchors.

## Hint 3

The "best" k is just the argmax of the ARI dict, then call the function once and
unpack into the exact module names the tests read:
```python
best_k = max(ari_by_k, key=ari_by_k.get)
return ari_by_k, best_k

# at module level:
ari_by_k, best_k = ari_vs_k(11)
```
Sanity check: ARI should be ~0.60 at k=2, peak ~0.61 at k=3, then fall to ~0.41
at k=4 and ~0.33 at k=6. The peak is at a *small* k (adding clusters past the
real rock structure makes the clustering agree *less* with the truth, not more.

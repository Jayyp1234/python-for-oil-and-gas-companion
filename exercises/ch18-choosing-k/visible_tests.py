# ── The function exists and reports an ARI for every k it swept ─────────
expect_true(callable(ari_vs_k), name="ari_vs_k is a function")
expect_true(set(ari_by_k.keys()) == {2, 3, 4, 6},
            name="ARI reported for all four k (2, 3, 4, 6)",
            hint="ari_by_k should be a dict {k: ari} with one entry per swept k.")

# ── The ARI curve: peaks at a small k, then collapses as k over-grows ───
# Verified at seed=11 with KMeans(n_init=10, random_state=0).
expect(ari_by_k[2], 0.598, tol={"abs": 0.02},
       name="ARI at k=2 ~ 0.60",
       hint="Score adjusted_rand_score(true_facies, km.labels_) for k=2.")
expect(ari_by_k[3], 0.615, tol={"abs": 0.02},
       name="ARI at k=3 ~ 0.61 (the peak)",
       hint="k=3 keeps an interpretable shale + two-sand split.")
expect(ari_by_k[4], 0.411, tol={"abs": 0.02},
       name="ARI at k=4 drops to ~0.41",
       hint="A fourth cluster starts slicing real rock into slivers.")
expect(ari_by_k[6], 0.326, tol={"abs": 0.02},
       name="ARI at k=6 collapses to ~0.33 -- over-splitting",
       hint="More clusters than rock types destroys agreement with the truth.")

# ── The lesson: the best k by ARI is SMALL, never the largest ───────────
expect_true(best_k in (2, 3),
            name="best k by ARI is small (2 or 3), NOT 6",
            hint="best_k = max(ari_by_k, key=ari_by_k.get); more clusters is not better.")

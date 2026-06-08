import numpy as np

# ── The function exists and the four module outputs are populated ────────
expect_true(callable(compare_clustering), name="compare_clustering is a function")
expect_true(ari_raw is not None and ari_engineered is not None
            and gas_purity_raw is not None and gas_purity_engineered is not None,
            name="all four module outputs are assigned",
            hint="Unpack compare_clustering(11) into the four module-level names.")

# ── RAW path: KMeans on the four standardised logs vs true facies ────────
expect(ari_raw, 0.4112, tol={"abs": 0.02},
       name="raw-log clustering ARI ~ 0.41",
       hint="KMeans(k=4) on the 4 standardised logs vs true facies.")
expect_true(ari_raw > 0.25,
            name="clustering recovers real structure, not noise",
            hint="An ARI well above 0 means the clusters track real rock types.")

# ── ENGINEERED path: the honest ARI trade-off (slightly LOWER) ───────────
expect(ari_engineered, 0.3544, tol={"abs": 0.03},
       name="engineered ARI ~ 0.35 (slightly LOWER -- the honest trade-off)",
       hint="Forcing out the rare gas cluster can cost some broad shale-vs-sand ARI.")

# ── Gas-cluster PURITY: the real, reproducible win ───────────────────────
expect(gas_purity_raw, 0.296, tol={"abs": 0.03},
       name="best raw cluster is only ~30% gas sand",
       hint="Raw logs cannot isolate the rare gas sand.")
expect(gas_purity_engineered, 0.353, tol={"abs": 0.03},
       name="engineered feature lifts gas-cluster purity to ~35%",
       hint="The density-neutron separation pulls gas sand into a purer cluster.")
expect_true(0.0 <= gas_purity_engineered <= 1.0,
            name="purity is a fraction")

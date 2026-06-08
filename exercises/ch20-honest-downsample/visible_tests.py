# ── The reduction function exists ───────────────────────────────────────
expect_true(callable(reductions), name="reductions is a function")

# ── min/max KEEPS the outage; mean-resampling HIDES it ──────────────────
expect(minmax_min, 0.0, tol={"abs": 1e-9},
       name="min/max decimation keeps the outage (its minimum is exactly 0)",
       hint="downsample keeps each bucket's lowest sample, so the 0 survives.")
expect_true(mean_resample_min > 500,
            name="mean-resampling's lowest bucket stays high -- the outage vanishes",
            hint="Averaging one zero with ~7 healthy days leaves a high mean.")
expect_true(hidden_by > 500,
            name="the outage mean-resampling hides is hundreds of bopd",
            hint="hidden_by = mean_resample_min - minmax_min.")

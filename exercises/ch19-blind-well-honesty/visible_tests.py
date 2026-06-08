# ── Both evaluation protocols exist ─────────────────────────────────────
expect_true(callable(leave_one_well_out_r2), name="leave_one_well_out_r2 is a function")
expect_true(callable(pooled_random_split_r2), name="pooled_random_split_r2 is a function")

# ── The honest held-out score and the leaky pooled score ────────────────
# Verified on the embedded five-well field (RandomForest, random_state=0).
expect(honest_r2, 0.855, tol={"abs": 0.02},
       name="honest leave-one-well-out R2 ~ 0.855",
       hint="Train on the other wells, predict each held-out well, score once over all.")
expect(leaky_r2, 0.924, tol={"abs": 0.02},
       name="leaky pooled-random-split R2 ~ 0.924",
       hint="A random row split lets depth-neighbours leak across train/test.")

# ── The lesson: the random split inflates the apparent accuracy ─────────
expect_true(leaky_r2 > honest_r2 + 0.03,
            name="the pooled split reports a markedly higher R2 than the honest one",
            hint="Same model, better-looking score -- that gap is leakage, not skill.")
expect_true(0.0 < honest_r2 < leaky_r2 <= 1.0,
            name="both are valid R2 values and the honest one is the lower (true) skill")

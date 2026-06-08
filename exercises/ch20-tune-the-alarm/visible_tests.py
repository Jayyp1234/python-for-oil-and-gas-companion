# ── The sweep exists and covers the default thresholds ──────────────────
expect_true(callable(sweep_stale), name="sweep_stale is a function")
expect_true(set(sweep.keys()) == {0, 1, 2, 3}, name="sweep has a count for thresholds 0,1,2,3")

# ── A too-tight threshold floods the triage list; a sane one isolates it ─
expect(sweep[0], 4, tol={"abs": 0},
       name="threshold 0 flags 4 wells (3 are just a 1-day telemetry lag)")
expect(sweep[1], 1, tol={"abs": 0},
       name="threshold 1 already drops to 1 well")
expect(sweep[2], 1, tol={"abs": 0},
       name="threshold 2 flags exactly OD-001 (the genuinely stale feed)")
expect(sweep[3], 0, tol={"abs": 0},
       name="threshold 3 flags nothing -- even OD-001 is only 3 days stale")

# ── The count never rises as the threshold loosens ─────────────────────
expect_true(sweep[0] >= sweep[1] >= sweep[2] >= sweep[3],
            name="flag count is non-increasing as the threshold rises")
